"""Build local CurseForge and Fabric-server ZIPs from the pinned public lock.

JARs are downloaded to the user's machine; do not publish the generated ZIPs
without checking every component's redistribution terms.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent
LAUNCHER_URL = 'https://meta.fabricmc.net/v2/versions/loader/26.3/0.19.5/1.1.2/server/jar'
LAUNCHER_SHA256 = '0b56ad54d762172e8b8748e467f584f071e4dedecd93dc336cf2c68837e790be'


def validate_file(path: Path, record: dict) -> bool:
    if not path.is_file() or path.stat().st_size != record['fileSize']:
        return False
    with path.open('rb') as stream:
        h1, h512 = hashlib.sha1(), hashlib.sha512()
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h1.update(chunk); h512.update(chunk)
    return h1.hexdigest() == record['hashes']['sha1'] and h512.hexdigest() == record['hashes']['sha512']


def checked_path(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or len(path.parts) != 2 or path.parts[0] != 'mods' or path.suffix.lower() != '.jar' or '..' in path.parts or '\\' in value:
        raise ValueError(f'Invalid mod path: {value}')
    return path


def fetch(url: str, dest: Path) -> None:
    tmp = dest.with_name(dest.name + '.download')
    try:
        request = Request(url, headers={'User-Agent': 'AventuraLocalBuilder/1.0'})
        with urlopen(request, timeout=90) as src, tmp.open('wb') as out:
            for chunk in iter(lambda: src.read(1024 * 1024), b''): out.write(chunk)
        tmp.replace(dest)
    finally:
        tmp.unlink(missing_ok=True)


def ensure_mod(record: dict, cache: Path) -> Path:
    name = checked_path(record['path']).name
    dest = cache / name
    if validate_file(dest, record): return dest
    errors = []
    for url in record['downloads']:
        try:
            if not url.startswith('https://'): raise ValueError('HTTPS required')
            fetch(url, dest)
            if validate_file(dest, record): return dest
            errors.append('hash/size mismatch')
        except Exception as error: errors.append(str(error))
    raise RuntimeError(f'Could not verify {name}: {errors}')


def assemble(index: dict, files: dict[str, Path], launcher: Path, output: Path) -> tuple[Path, Path]:
    deps = index['dependencies']
    if deps != {'minecraft': '26.3', 'fabric-loader': '0.19.5'}:
        raise ValueError('Launcher pin must be reviewed for these dependencies')
    if hashlib.sha256(launcher.read_bytes()).hexdigest() != LAUNCHER_SHA256:
        raise ValueError('Fabric server launcher SHA-256 mismatch')
    seen = set()
    for record in index['files']:
        name = checked_path(record['path']).name
        if name in seen or name not in files or not validate_file(files[name], record): raise ValueError(f'Unverified or duplicate mod: {name}')
        seen.add(name)
    output.mkdir(parents=True, exist_ok=True)
    client = output / 'aventura-public8-local-CurseForge.zip'
    server = output / 'aventura-public8-local-server.zip'
    if client.exists() or server.exists(): raise FileExistsError('Choose an empty output directory; existing packages are never overwritten')
    manifest = {'minecraft': {'version': deps['minecraft'], 'modLoaders':[{'id':'fabric-'+deps['fabric-loader'],'primary':True}]},
                'manifestType':'minecraftModpack','manifestVersion':1,'name':'Aventura public.8 local','version':'0.7.0-public.8','author':'Community port contributors','files':[],'overrides':'overrides'}
    config = ROOT / 'overrides/config/cobblemonraiddens/common.json5'
    readme = ('LOCAL ASSEMBLY - EXPERIMENTAL\nJava 25 required. Read https://aka.ms/MinecraftEULA and set eula=true only if you agree.\n'
              'Run iniciar-servidor.bat. This bundle has no world or user data. Online-mode is enabled.\n'
              'Use the exact matching public.8 client. JEI runs on both sides; Mod Menu is client-only.\n'
              'Do not redistribute the generated ZIP without reviewing all component licenses.\n')
    with ZipFile(client,'x',compression=ZIP_DEFLATED,compresslevel=6) as c, ZipFile(server,'x',compression=ZIP_DEFLATED,compresslevel=6) as s:
        c.writestr('manifest.json',json.dumps(manifest,indent=2)+'\n')
        for record in index['files']:
            name = checked_path(record['path']).name; path = files[name]
            if record.get('env',{}).get('client','required') != 'unsupported': c.write(path,'overrides/mods/'+name)
            if record.get('env',{}).get('server','required') != 'unsupported': s.write(path,'mods/'+name)
        c.write(config,'overrides/config/cobblemonraiddens/common.json5');s.write(config,'config/cobblemonraiddens/common.json5')
        s.write(launcher,'fabric-server-launch.jar')
        s.writestr('eula.txt','eula=false\n')
        s.writestr('server.properties','online-mode=true\nserver-port=25565\nserver-ip=\nlevel-name=world\nwhite-list=false\n')
        s.writestr('iniciar-servidor.bat','@echo off\r\ncd /d "%~dp0"\r\njava -Xms1G -Xmx4G -jar fabric-server-launch.jar nogui\r\npause\r\n')
        s.writestr('LEIA-ME.txt',readme)
    for path in (client,server):
        digest=hashlib.sha256(path.read_bytes()).hexdigest()
        path.with_suffix(path.suffix+'.sha256').write_text(digest+'  '+path.name+'\n',encoding='ascii')
    return client,server


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,default=ROOT/'dist'/'local-cache')
    parser.add_argument('--output',type=Path,default=ROOT/'dist'/'local-assembled')
    args=parser.parse_args();index=json.loads((ROOT/'modrinth.index.json').read_text(encoding='utf8'))
    args.cache.mkdir(parents=True,exist_ok=True)
    files={checked_path(item['path']).name:ensure_mod(item,args.cache) for item in index['files']}
    launcher=args.cache/'fabric-server-launch-26.3-0.19.5.jar'
    if not launcher.is_file() or hashlib.sha256(launcher.read_bytes()).hexdigest()!=LAUNCHER_SHA256: fetch(LAUNCHER_URL,launcher)
    client,server=assemble(index,files,launcher,args.output)
    print('Locally assembled:',client,server,sep='\n')
    print('Generated archives include third-party JARs: review redistribution terms before sharing.')

if __name__=='__main__': main()
