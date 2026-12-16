# KITT ecosystem 0.16.84 — Agent CLI 1.1.1 shell reliability

- Agent CLI 1.1.1: `7645ea01b31233bc03d2a1c08475ef6c032bc194`; bounded shell-first recovery, receipts, and experimental pre-final validation. JSON remains the default.
- Assistant Runtime 0.4.55: `a93c613313277a045b32294a95875292cecf049d`; Python dependency, uv lock and two CI source pins aligned to Agent CLI 1.1.1.
- AI Workers, Evals, Evolution 0.1.92: `07d50aa32cb85a2ed06b4d7611b8505f14f61139`; synchronized package versions and uv locks.
- Experimental Android Agent APK 0.1.1: `c0d2ef4f86b4fa46bf77a707aa2f060ede6236b7`; Agent revision and ACP/runtime imports aligned. The APK is independent of the seven-module ecosystem installer. Android build and device acceptance are not asserted.
- Protocol, Memory, Toolbox and Reverse Proxy retain their existing immutable revisions. No new dependencies.
- Agent release check uses the already published Assistant Runtime 0.4.54 revision, which accepts Agent 1.1.1; pinning the later Assistant 0.4.55 back into the immutable Agent commit would create a cyclic SHA dependency.
- Tags, release assets, and full live/sandbox integration remain subject to their existing release gates.
