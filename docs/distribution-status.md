# Distribution status and next steps

Public.9 pins the resource-fix Mega candidate. Its exact locally assembled client and server JARs completed an offline Zubat raid and saved a raid pouch. Earlier checks below refer to public.8 unless otherwise stated. This is a community experimental Fabric port,
not an official Cobblemon release or an approved Modrinth/CurseForge listing.

| Route | Today | Remaining work |
| --- | --- | --- |
| GitHub + `.mrpack` | public.8 is a GitHub prerelease. A Prism import downloaded 19 pinned JARs and their hashes matched. | Easier discovery and clear release announcements; players update manually. |
| Local CurseForge ZIP | The local builder downloads and verifies the same pinned files and assembles a CurseForge-format ZIP. | Import this exact generated ZIP in the CurseForge application; document the result. The builder requires Python and network access. |
| Dedicated server | The local builder produces a matching server ZIP. An isolated offline server started; an offline local raid using the exact assembled client/server JARs returned a reward. | Authenticated connections, two players, raid capture rewards and migration of a copied real world remain to be checked. |
| Individual ports | Seven linked projects have experimental GitHub prereleases with their own dependencies and notices. | Keep a synchronized compatibility matrix and validate each new release against the pack before updating its pins. |
| Modrinth or CurseForge listing | Not currently listed as an approved project. | Review all upstream licenses, platform rules, file availability and permissions before submission; linking to a file does not automatically grant permission to redistribute it. |

The `.mrpack` itself contains references and hashes, not the private sounds.
Generated local ZIPs do contain third-party JARs: they are for local use and
must not be republished without checking each component's redistribution terms.
The private r31 package is separate and must not be published. It contains
privately supplied voices.

On 19 December, all 19 public.9 pinned download URLs responded to an HTTP HEAD request,
and the 19 JARs in the locally assembled public client passed the private-voice
resource and mapping guard. URL availability can change; this is not a fresh
download or a substitute for verifying the hashes when installing.

Modrinth notes that [directly shared files require manual updates](https://support.modrinth.com/en/articles/8797522-sharing-modpacks).
For a listing, its [current external-content rules](https://modrinth.com/news/article/modpack-permissions/)
need review. CurseForge's [submission guide](https://support.curseforge.com/support/solutions/articles/9000198500-exporting-a-modpack-for-curseforge-project-submission)
describes its review process for unlisted third-party mods. These platform rules
are distinct from individual project licenses and can change.

Recommended order: validate the exact CurseForge import; perform the deferred
authenticated two-player and capture tests; track component provenance and
permissions per pinned file; then decide whether a platform submission adds
enough value to justify its maintenance. Until then, advertise the GitHub
prerelease and the existing `.mrpack` as experimental, with backups and explicit
version pins.

The [public.9 artifact source inventory](artifact-provenance-public9.md) lists the host and
declared Fabric license metadata for each of the 19 pinned JARs. It highlights
where individual project and asset terms still need review before redistribution.
