# Fork and pull-request review

Reviewed 16 December 2026 against upstream `aa568a50ff9ef9797b08a61a6c248e1513333a31`. Public fork default branches and additional branches were enumerated. Being ahead in Git does not by itself establish that a fix is absent from upstream.

## Integrated changes

- [leolobato PR #60](https://github.com/ItsBlurf/PoorDS4/pull/60), commit `58716978d1a6e1ec886a84a1419c4f0540d7775c`: validate high-linked import slots using the module’s own segments. Original commit retained through merge.
- [jazscale PR #50](https://github.com/ItsBlurf/PoorDS4/pull/50), commit `7278956b51041863640da82591b9c75fe3d97386`: share nested-executable selection between discovery and installation. Imported runtime, tests and architecture notes; combined test registration reconciled with PR #60.
- [bobrass PR #51](https://github.com/ItsBlurf/PoorDS4/pull/51), commit `7972114eaa67432f2a4acded4cea545cdc1c4100`: optional focus context and diagnostics in bug reports.
- [carnagexix/nba2k27-fix](https://github.com/carnagexix/nba2k27-fix), commit `9494acd873000352de2761ddf657e966c7fa2b4a`: retain successful native connectionType metadata and use zero when synthesizing unusable metadata. Upstream incorrectly called byte 0x0a the controller class; its own ABI identifies that byte as connectionType and class at 0x10. Added 216 checks covering both callbacks, all modeled connection types, geometry/error fallback, native DualSense passthrough and buffer guards. The new test fails against upstream. This fork does not claim independent NBA gameplay verification.

## Open PRs already superseded by upstream

PRs [#37](https://github.com/ItsBlurf/PoorDS4/pull/37), [#41](https://github.com/ItsBlurf/PoorDS4/pull/41) and [#42](https://github.com/ItsBlurf/PoorDS4/pull/42) target the older RC51 code. Upstream v0.2.0 already scans ordinary callable relocations and uses newer native-controller and per-user routing implementations. The current recorded-routing tests exercise mixed controllers, four independent feeds, handle generations, client ownership and late opens. The older patches do not apply cleanly; they were not copied over these newer implementations.

## Fork inventory

| Fork | Ahead / behind upstream | Decision |
| --- | --- | --- |
| [carnagexix/nba2k27-fix](https://github.com/carnagexix/nba2k27-fix) | 2 / 0 | Connection metadata fix integrated; build flags and game-specific branding omitted. |
| [cualquiercosa327/PoorDS4](https://github.com/cualquiercosa327/PoorDS4) | 0 / 0 | No commits ahead on default branch; no additional fix selected. |
| [jonathaneji02-lang/PoorDS4](https://github.com/jonathaneji02-lang/PoorDS4) | 0 / 0 | No commits ahead on default branch; no additional fix selected. |
| [leolobato/PoorDS4](https://github.com/leolobato/PoorDS4) | 1 / 0 | PR #60 integrated. |
| [Narutoche/PoorDS4fork-001](https://github.com/Narutoche/PoorDS4fork-001) | 0 / 0 | Rumble-options branch adds configuration, diagnostics and a read-only HID probe. Deferred: it does not establish physical rumble delivery, and extends the first release beyond input compatibility. |
| [CyberWhichcraft/PoorDS4](https://github.com/CyberWhichcraft/PoorDS4) | 0 / 0 | No commits ahead on default branch; no additional fix selected. |
| [bobrass/PoorDS4](https://github.com/bobrass/PoorDS4) | 0 / 0 | Additional focus-diagnostics branch integrated as PR #51. |
| [jazscale/PoorDS4](https://github.com/jazscale/PoorDS4) | 1 / 0 | PR #50 integrated. |
| [signingup/PoorDS4](https://github.com/signingup/PoorDS4) | 0 / 1 | No commits ahead on default branch; no additional fix selected. |
| [nromero125/PoorDS4](https://github.com/nromero125/PoorDS4) | 0 / 18 | Additional mixed-controller branch predates current upstream ownership/routing fixes. |
| [rpromas/PoorDS4](https://github.com/rpromas/PoorDS4) | 4 / 18 | PRs #37/#41/#42 superseded by newer upstream routing. |
| [RustedByte93/PoorDS4-Homebrew](https://github.com/RustedByte93/PoorDS4-Homebrew) | 0 / 18 | Additional import-hook branch reviewed; ordinary imports are already supported upstream. No replacement of the newer scanner. |
| [freekvlier/PoorDS4](https://github.com/freekvlier/PoorDS4) | 0 / 18 | No commits ahead on default branch; no additional fix selected. |
| [8anas9anas1-sudo/PoorDS4](https://github.com/8anas9anas1-sudo/PoorDS4) | 0 / 18 | No commits ahead on default branch; no additional fix selected. |
| [ModyYasser/PoorDS4](https://github.com/ModyYasser/PoorDS4) | 10 / 18 | Older RC51 slot/refactor changes and repeated CI/toolchain changes. Do not remove current slot-zero reader behavior or replace the pinned build. |
| [Paliddo86/poords4](https://github.com/Paliddo86/poords4) | 60 / 18 | Large older-RC51 multiplayer/discovery/logging rewrite, 18 commits behind upstream. Per-user routing, discovery, ownership cleanup and logging overlap newer upstream code; wholesale merge deferred. Debounced feed masks may retain stale input and need dedicated console evidence. |
| [AlisaCodeDragon/PoorDS4](https://github.com/AlisaCodeDragon/PoorDS4) | 0 / 18 | No commits ahead on default branch; no additional fix selected. |
| [ayasns/PoorDS4](https://github.com/ayasns/PoorDS4) | 0 / 35 | No commits ahead on default branch; no additional fix selected. |

## Validation and limits

The combined source passes 27 host tests. These model Sony calls and transport contracts; they are not console gameplay tests. The release workflow must additionally compile all three payloads, validate ELF layout, inspect the copied reader and callback regions and publish matching source/checksums.

PC5’s reported `import_scan_error=shared_object` remains unconfirmed. Eight-player support and working DS4 vibration are not claimed. Test the combined build on a PS5 before treating it as stable. Original GPL notices and upstream attribution are retained.
