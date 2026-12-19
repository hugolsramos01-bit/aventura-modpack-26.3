<div align="center">

# Aventura · Cobblemon 26.3

**A community adventure, assembled from pinned Fabric ports.**

[Install](#install) · [What is included](#what-is-included) · [Build and verify](#build-and-verify) · [Português](README.pt-BR.md)

</div>

> **Experimental public candidate.** This unofficial community modpack uses
> pre-release ports and is not endorsed by the original projects. Back up worlds
> and use a separate instance. A dedicated-server startup does not prove that
> every client feature, battle or multiplayer scenario works.
>
> **Use public.8 or newer.** Public.7 can crash when choosing a raid move.
> The earlier public.1 candidate had trainer-data
> synchronization and missing ambient sound reference issues; public.2 could
> crash when rendering an NPC with a malformed trainer ID. Public.3 used Raid
> Dens dev.3, whose crystal interaction could fail to start a raid.

## Install

Download the [experimental `.mrpack` pre-release](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/releases/tag/aventura-0.7.0-26.3-public.9) and import
it in a launcher that supports the Modrinth modpack format. The launcher must
be able to fetch the pinned downloads from Modrinth's CDN and GitHub (including
raw.githubusercontent.com). Use **Minecraft Java 26.3**, **Fabric Loader 0.19.5** and **Java
25**. This is a direct GitHub distribution, not a claim that the pack has been
approved for publication on Modrinth or CurseForge. CurseForge's local ZIP
format is different; importing `.mrpack` in CurseForge is not assumed to work.

For example, in Prism Launcher choose **Add Instance → Import**, select the
downloaded `.mrpack` and finish the import. Prism may warn that some downloads
are hosted outside Modrinth and CurseForge; review their sources before deciding
whether to continue. The launcher downloads the mods and Minecraft files, so an
internet connection and a Microsoft account for normal play are needed.

On a dedicated server, install the server-supported mods from the same lock;
JEI is required on client and server; Mod Menu is marked client-only. All players and the
server must use matching builds. Back up existing worlds before upgrading.

## What is included

The Macaw-furniture profile pins Cobblemon, Aventura, Raid Dens, Asymmetric
Battles, Mega Showdown, RCT API, RCT Mod and their dependencies. It references
19 exact JARs via URLs and SHA-1/SHA-512 hashes; the `.mrpack` does not embed
the JARs. The original projects have different licenses and remain credited in
their respective repositories. The [community port index](https://github.com/hugolsramos01-bit/cobblemon-26.3-ecosystem)
links the sources, releases and known limitations.

| Included port | Version in public.9 |
| --- | --- |
| Cobblemon | 1.8.4 · 26.3 dev.2 |
| Asymmetric Battles API | 1.5.1 · 26.3 dev.2 |
| Raid Dens | 0.14.4 · 26.3 dev.5 |
| RCT API / RCT Mod | 0.16.2 public.1 / 0.19.2 public.3 |
| Mega Showdown | 1.3.1 · 26.3 dev.4 resource candidate |
| Aventura addon | 0.7.0 dev.1, Macaw profile |

These are the versions pinned by this pack, not a promise that arbitrary newer
builds work together. See `modrinth.index.json` for every file and hash.

This public profile does not include the separately supplied private Pokémon
voices. The optional [ambient sound guide](https://github.com/hugolsramos01-bit/cobblemon-26.3-fabric-port/blob/fabric/26.3-cobblemon-1.8.4/docs/custom-pokemon-ambience.md)
explains how to add audio you are authorized to use.

## Build and verify

Python 3 is sufficient; no third-party Python packages are required.

```sh
python verify_downloads.py  # downloads each pinned file and checks its hashes
python build.py             # creates dist/aventura-26.3-public9.mrpack
```

Public.9 updates Mega Showdown to remove redundant sound registrations and correct the Wishing Weald crystal palette. The exact locally assembled public.9 client and server completed an offline raid and saved a raid pouch; the earlier public.8 checks below remain historical.

## Current validation

| Check | Result and limit |
| --- | --- |
| Downloads | Prism imported public.8 and all 19 installed JARs matched the pinned hashes. The imported client connected to an offline dedicated server and received 1,559 trainer records. |
| Starter and trainer | The Prism-imported public.8 client connected to an offline dedicated server and won a trainer battle with a level-100 test Pokémon. Starter selection was checked in the imported public.7 client. |
| Mega Evolution | A client GameTest with the installed public.8 JARs selected Mega in the battle GUI and checked a turn, victory and reversion. |
| Raid | Separate offline client/server processes using the exact locally assembled public.8 JARs defeated Zubat and obtained a raid pouch, with a test-only client helper. |
| public.9 raid | Exact locally assembled public.9 client and server defeated Zubat and saved a raid pouch with an opt-in test helper. |
| Pending | CurseForge app import, physical keypress, capture reward, authenticated multiplayer and two-player raids. |

See the [Portuguese test checklist](README.pt-BR.md#roteiro-curto-de-teste-da-public9), the [community port index](https://github.com/hugolsramos01-bit/cobblemon-26.3-ecosystem) and the [archived validation history](docs/validation-history.md) for details and earlier tests. Report reproducible issues with exact versions, steps and logs after removing private information.

## Local CurseForge and server assembly

On Windows, download the [repository ZIP](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/archive/refs/heads/main.zip),
extract it, install Python 3 if necessary, and run
`Montar-CurseForge-e-servidor.bat`. The generated client and server ZIPs are in
`dist/local-assembled`. In CurseForge, import the client ZIP under Minecraft →
Create Custom Profile → Import; extract the other ZIP for a server.

On any supported system, run `python build_local_distributions.py` with Python 3. It downloads the pinned
JARs from their pinned sources, verifies size, SHA-1 and SHA-512, and builds a
CurseForge-importable ZIP and a server ZIP under `dist/local-assembled`. Existing
instances and worlds are not modified; existing packages are never overwritten.
Use `--output PATH` to select another output directory.

For the extracted server, read the Minecraft EULA and set `eula=true` only if
you agree; start `iniciar-servidor.bat` with Java 25. Use matching client and
server builds. Generated ZIPs contain third-party files: review every component's
redistribution terms before sharing. They are assembled locally and do not
contain the private voices.

This particular generated ZIP has been checked structurally, but importing it
in the CurseForge app has not yet been verified. The `.mrpack` import was tested
in Prism. Directly downloaded pack files do not automatically update from
GitHub; install a newer release manually after backing up your world.

The optional [raid smoke-test tool](tools/raid-smoke/README.md) is meant for a
disposable world and does not run on a schedule.

See [distribution status](docs/distribution-status.md) for tested installation
routes, outstanding multiplayer checks and the requirements for a future
platform listing.

The locally assembled public.8 server was also started in a fresh, loopback-only offline test world and registered 1,559 trainers. This checks startup, not authenticated multiplayer.

A separate offline raid run with the exact locally assembled public.8 client and server JARs defeated Zubat and saved a raid pouch, using the opt-in test helper. Capture rewards and multiplayer remain untested.
