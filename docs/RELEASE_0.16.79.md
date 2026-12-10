# KITT ecosystem 0.16.79 — Agent CLI 1.0.0

## Component changes

- Agent CLI: version 1.0.0 at `f8e6c6ee8358bbf86d12c13f764964c0538e528c`; runtime architecture and dependency refresh. CI: critical contracts, Docker, and Podman passed. Windows package smoke was skipped.
- Assistant Runtime: version 0.4.50 at `019131ab2c1d8bd4bc59fcb63097a73f3d8c740e`; dependency range `kitt-agent-cli>=1.0.0,<2`; uv lock and both CI checkouts use the Agent SHA above.
- AI Workers, Evals, and Evolution: version 0.1.87 at `ff92a7d3215dd54c9d9081d5bdc55ca7813435f1`; Evals/Evolution pin the Agent SHA above. Root workers lock updates yanked PyAV 19.0.0 to 19.0.2.
- Protocol, Memory, Toolbox, and Reverse Proxy pins are unchanged.

## Validation

- Agent CLI PR checks passed: critical contracts, Docker runtime smoke, Podman runtime smoke. Windows smoke skipped.
- Agent local regression suite: 1,044 passed, 4 skipped, 142 subtests; Ollama smoke: 3 passed.
- Assistant runtime suite: 80 passed and 2 subtests passed locally; CI Python runtime, core, Linux lifecycle, Windows lifecycle, and HUD jobs passed.
- AI Workers/Evals/Evolution: 35 passed; root and package `uv lock --check` passed.
- Installer manifest and main-head freshness checks passed for all seven components. Post-merge integration passed installer syntax, Windows portable install, clean main installation, immutable revision checks, and release-channel Assistant lock smoke.

## Unverified

- Real QEMU guest end-to-end execution remains **UNVERIFIED**. Prior attempts were blocked during mission execution or image transfer; the Debian image digest was independently matched to the official SHA-512.
- Windows package smoke was skipped by Agent CI. Assistant macOS lifecycle remained queued and is **UNVERIFIED**; the merge used the repository-configured administrator bypass after all other checks passed.
