# Optional raid smoke-test client helper

This developer tool drives one offline, local, single-player raid with the public.9 mod set. It is not part of the player pack and never runs on a schedule. It requires the explicit JVM flag `-Daventura.external.probe=true` and the helper acts only when the connected server address is exactly `127.0.0.1:25642`. **Use a new disposable client and world:** this probe sends privileged commands, teleports the player and creates a den. The address check does not identify or protect an existing world running on that port.

## Build

Install JDK 25. Supply the absolute path to a separately installed public.9 mod directory, whose files have been verified against this repository's `modrinth.index.json`. On Windows, from this directory:

```powershell
$env:JAVA_HOME = 'C:\path\to\jdk-25'
.\gradlew.bat build "-PmodsDir=C:/path/to/public9/mods"
```

On other platforms use `./gradlew`. Put the resulting `build/libs/aventura-raid-smoke.jar` into a **disposable copy** of the client instance. Do not install it in a server or normal play instance. The test only activates with the flag above.

## Run once

1. Assemble a fresh local public.9 server with `python build_local_distributions.py` at the repository root, extract it into a new directory and accept the Minecraft EULA only if you agree. Set `server-ip=127.0.0.1`, `server-port=25642`, `online-mode=false`, and disable whitelist **only in this disposable local server**. Never expose an offline-mode server to a network. Start it with Java 25 and retain its console.
2. On the server console, prepare a clear arena before the client joins:

   ```
   execute in minecraft:overworld run forceload add -16 0 0 16
   execute in minecraft:overworld run fill -8 63 4 -2 68 14 minecraft:air
   execute in minecraft:overworld run fill -8 62 4 -2 62 14 minecraft:stone
   ```

   Add `-Daventura.external.probe=true` to the disposable client's JVM arguments, start it and connect to `127.0.0.1:25642`. Then on the server console run `op <player>`, `execute as <player> run pokegive <player> bulbasaur level=10` and `execute as <player> run pokegive <player> charizard level=100`. The Charizard must be in party slot 2. Use a newly generated test world, not a real save.
3. After its initial delay, the helper waits for the second party slot, teleports the player, creates a Zubat raid, challenges the boss, selects moves and requests the reward.
4. Inspect the client log for `[EXTERNAL RAID]` phases and `reward response sent`; verify the reward separately in the player's inventory/save. A timeout, crash or `[EXTERNAL RAID] ERROR` is a failure, not a pass. Save both logs. Stop the server with `stop`, remove the flag and discard the test instance/world.

This probes a single automated route; it does not prove capture rewards, physical key input, authenticated networking, or two-player raids. The helper uses implementation-specific APIs and coordinates and must be revalidated if mod versions change.

## Check Mew and Mewtwo resources

The same test-only JAR offers a separate opt-in check with
`-Daventura.model.probe=true`. Once a player enters a world it checks that Mew
and Mewtwo resolve Pokémon posers and textures, and their `_fetus` resources
resolve fossil posers and textures. Look for both `[MODEL PROBE] PASS` lines or
an `[MODEL PROBE] ERROR` in the client log. The check only reads loaded model
state; it does not create a Pokémon or establish visual correctness. It is
disabled when the flag is absent. The private r32 pack passed this check in an
isolated local client and server.

## Inspect loaded sound-event weights

Use `-Daventura.sound.probe=true` in a disposable client to log the registered
weights for a Cobblemon bottle-break event, a Mega cry and, if installed, a
Bulbasaur ambient event. `[SOUND PROBE]` is a read-only diagnostic; `ambient=-1`
means that optional event is absent. Weight is not a volume measurement and
does not by itself establish that a sound is audible. The probe is disabled by
default.

The helper build was exercised against a separate client and fresh dedicated server with the private r30 integration (Raid Dens dev.5 and Asymmetric Battles dev.2): it defeated Zubat and the disposable player save contained a raid pouch. A separate run using the exact JARs from the locally assembled public.8 client and server ZIPs also defeated Zubat and saved a raid pouch.

A separate run using the exact locally assembled public.9 client and server JARs defeated Zubat and saved a raid pouch.
