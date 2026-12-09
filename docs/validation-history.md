# Validation history (archived 9 December 2026)

This snapshot preserves earlier validation notes. See the [main README](../README.md) for current guidance.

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

Download the [experimental `.mrpack` pre-release](https://github.com/hugolsramos01-bit/aventura-modpack-26.3/releases/tag/aventura-0.7.0-26.3-public.8) and import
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

| Included port | Version in public.8 |
| --- | --- |
| Cobblemon | 1.8.4 · 26.3 dev.2 |
| Asymmetric Battles API | 1.5.1 · 26.3 dev.2 |
| Raid Dens | 0.14.4 · 26.3 dev.5 |
| RCT API / RCT Mod | 0.16.2 public.1 / 0.19.2 public.3 |
| Mega Showdown | 1.3.1 · 26.3 dev.2 |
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
python build.py             # creates dist/aventura-26.3-public8.mrpack
```

On 5 December 2026, Prism Launcher 12.0.0 imported the published public.2 `.mrpack`
from GitHub into a separate instance. All 19 downloaded JARs matched the
manifest's sizes, SHA-1 and SHA-512 hashes. The public.2 set was also checked with an external offline client and a
disposable loopback-only dedicated server. The client connected, confirmed
loading 1,559 trainer records, and did not report missing private voice paths.
The earlier connection check used a manually assembled instance. A second
offline loopback check used the instance imported by Prism: it connected,
received the trainer snapshot and selected Bulbasaur in the starter screen.
The published public.3 `.mrpack` was also imported in Prism and its 19
downloaded JARs matched the manifest hashes. A separate copy with the public.3 RCT JAR rendered a malformed-ID trainer
without crashing. The imported public.3 client also selected a starter,
started an RCT trainer battle, played one move, observed the opponent response
and forfeited. The public.4 component set with Raid Dens dev.4 connected in an
external offline client/server test. The crystal and required-key paths passed
separately in a client/dedicated-server GameTest. Import of the public.4
`.mrpack`, trainer victory, Mega Evolution and a complete raid in this pack,
and authenticated multiplayer remain unverified. Report
issues with the exact versions, steps and logs, excluding private information.

## public.5 validation

Cobblemon dev.2 fixes an owned Pokémon defense sensor crash observed while starting a raid. The exact installable Cobblemon JAR passed a client/dedicated-server GameTest that opened a raid battle and checked the battler’s AI memory; it also started in a separate offline server with a similar server set that used Mega Showdown dev.1 and also contained two client-only mods. This does not establish a complete raid, trainer victory, Mega Evolution or authenticated multiplayer in public.5. The public.5 `.mrpack` has not yet been imported in a launcher.

A separate Mega Showdown development GameTest subsequently used the exact public.5 Cobblemon JAR (SHA-256 verified). It exercised Mega Evolution through the battle interface and network, a Showdown turn, victory and party reversion. The Mega Showdown source/runtime was tested in isolation rather than as the complete public.5 installed modpack.

A further GameTest loaded the 12 other public.5 mod JARs (hash verified) alongside the exact public Cobblemon JAR and the Mega Showdown development project. Mega Evolution, victory and reversion passed. This still does not verify the installed `.mrpack` or the published Mega Showdown JAR in that scenario. An initial test with Jade 26.3.5, which is not part of the pack, exposed a Raid Dens/Jade startup incompatibility; Jade was removed before this successful test.

## public.6 validation

Public.6 updates Raid Dens to dev.5, fixing its startup incompatibility with Jade. Jade itself is not included. The exact Raid Dens dev.5 JAR and the other public.5 components were loaded with Jade in a Mega Showdown development GameTest, which passed Mega Evolution, victory and reversion. Separately, Raid Dens development tests passed server and client checks with and without Jade. These checks do not verify the installed Mega JAR, a complete raid or authenticated multiplayer.

The published public.6 asset was downloaded again from GitHub and its archive, version ID, 19 unique mod paths and SHA-256 were checked. This is an archive check, not a launcher import.

A disposable offline dedicated server subsequently started and stopped cleanly with exactly the 17 server-supported public.6 JARs, all verified against the manifest SHA-512. No client connected during this startup test.

On 9 December 2026, Prism Launcher 12.0.0 imported the published public.6 `.mrpack` into a separate instance. All 19 downloaded JARs matched the manifest sizes, SHA-1 and SHA-512. Import verification does not by itself validate gameplay.

## public.7 connection fix

Public.6 incorrectly marked JEI client-only. With an exact 17-mod public.6 server, the Prism-imported client disconnected during recipe synchronization when JEI accessed an unbound vanilla item tag. Adding the same JEI JAR to the disposable loopback server allowed that client to stay connected and receive 1,559 trainer records. Public.7 marks JEI required on both sides.

On 9 December 2026, Prism Launcher 12.0.0 imported the public.7 `.mrpack`; all 19 client JARs matched the manifest hashes. The imported client connected to a disposable offline server with the exact 18 server JARs, received 1,559 trainer records and selected a starter. In a follow-up session, it defeated an RCT trainer using a level 100 Charizard created with a command. It also opened a command-created Zubat den and entered its raid arena. The raid battle itself did not start during this automation attempt; this alone does not establish a mod defect. A complete raid, Mega Evolution in this exact installed pack, and authenticated multiplayer remain unverified.

A separate Fabric client GameTest then loaded the 19 public.7 JARs (the Fabric API Maven artifact was checked against the imported JAR). In an integrated test world, Mega Evolution was selected in the battle GUI and the test checked a Showdown turn, victory and reversion. A separate client-to-test-server scenario opened a Zubat den and started a raid battle by sending its challenge packet; key-required and key-free crystal interactions also passed. An initial run logged trainer initialization exceptions in its in-process test server; after the test-only server bridge was initialized earlier, all cases passed and 1,559 trainers registered. Another run invoked the party-send keybind release handler against the boss and opened the battle. This simulates the release handler rather than a physical keypress, and does not test raid victory or rewards. Authenticated multiplayer and full raid completion remain pending.

An extended in-process raid test did not reach its first move: it reported the battle fled. Diagnostics showed the server battle resolving the boss to a client-world entity, consistent with state shared between the test's client and server in one process. This does not establish the behavior of a separate dedicated server; a separate-process raid test is still needed.

## public.8 raid target fix

Public.8 updates Asymmetric Battles to dev.2. In a separate-process offline test using the public.7 mods with this candidate on client and server, a test-only helper opened a Zubat den, chose a move in the GUI, won and selected the item reward. A raid pouch was present in saved player inventory. Public.8 itself still needs launcher import and authenticated multiplayer testing.
