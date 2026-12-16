Community fork of ItsBlurf/PoorDS4 for console testing. This is a prerelease, not a claim of confirmed PC5 gameplay compatibility.

Changes:

- PC5/prospero-win imports linked above address zero: integrate leolobato’s upstream PR #60.
- Launcher handoff to nested /app0 executables: integrate jazscale’s upstream PR #50.
- Preserve native controller connectionType metadata and use zero for synthesized fallback metadata, following carnagexix/nba2k27-fix (9494acd). Their fork reports restored NBA 2K27 digital input on 11.60; this combined build needs its own console testing.
- Include bobrass’s optional focus diagnostics in bug reports (upstream PR #51).
- Add 216 controller-metadata checks covering both information callbacks, native passthrough, error paths and buffer guards.

All 27 host tests must pass before publishing, and all three payloads are built and checked for ELF layout and copied-code references. Matching source, inspection reports and SHA-256 checksums are attached. Original GPL licensing and attribution are retained.

Testing needed: PC5 menu and a running game with DS4 alone and DS4 plus DualSense, both player orders, reconnects and launcher handoff. The separately reported import_scan_error=shared_object is not proven fixed. DS4 vibration and eight-player support are not claimed.

Stop an existing PoorDS4 instance with PoorDS4-stop.elf before loading this build. Connect the DS4 under the intended profile, load PoorDS4.elf and then start the application. PoorDS4-status.elf exports diagnostics. Keep the upstream release available for rollback.

Credits: ItsBlurf and the upstream contributors; leolobato, jazscale, bobrass and carnagexix for the integrated changes. See docs/FORK-REVIEW.md and NOTICE.md in the matching source.
