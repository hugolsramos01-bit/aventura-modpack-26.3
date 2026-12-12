import hashlib
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile
import build_local_distributions as builder

class LocalDistributionTests(unittest.TestCase):
    def test_paths_are_confined_to_mods(self):
        for value in ("../mods/a.jar", "mods/../a.jar", "mods/a.txt", "mods\\evil.jar", "/mods/a.jar"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                builder.checked_path(value)
        self.assertEqual(builder.checked_path("mods/a.jar").name, "a.jar")

    def test_hashes_and_side_selection(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); cache = root / "cache"; cache.mkdir()
            records = []
            for name, server in (("common.jar", "required"), ("client.jar", "unsupported")):
                data = name.encode(); (cache / name).write_bytes(data)
                records.append({"path": "mods/" + name, "fileSize": len(data), "hashes": {"sha1": hashlib.sha1(data).hexdigest(), "sha512": hashlib.sha512(data).hexdigest()}, "env": {"client": "required", "server": server}})
            launcher = root / "launcher.jar"; launcher.write_bytes(b"launcher")
            config = root / "overrides/config/cobblemonraiddens/common.json5"; config.parent.mkdir(parents=True); config.write_text("{}")
            index = {"dependencies": {"minecraft": "26.3", "fabric-loader": "0.19.5"}, "files": records}
            with patch.object(builder, "ROOT", root), patch.object(builder, "LAUNCHER_SHA256", hashlib.sha256(b"launcher").hexdigest()):
                client, server = builder.assemble(index, {r["path"].split("/")[1]: cache / r["path"].split("/")[1] for r in records}, launcher, root / "out")
                with ZipFile(client) as z: self.assertIn("overrides/mods/client.jar", z.namelist())
                with ZipFile(server) as z:
                    self.assertIn("mods/common.jar", z.namelist())
                    self.assertNotIn("mods/client.jar", z.namelist())
                    self.assertEqual(z.read("eula.txt"), b"eula=false\n")
                with self.assertRaises(FileExistsError): builder.assemble(index, {r["path"].split("/")[1]: cache / r["path"].split("/")[1] for r in records}, launcher, root / "out")
                (cache / "common.jar").write_bytes(b"tampered")
                self.assertFalse(builder.validate_file(cache / "common.jar", records[0]))

if __name__ == "__main__": unittest.main()
