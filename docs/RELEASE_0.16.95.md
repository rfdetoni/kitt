# KITT 0.16.95

- Agent CLI 2.5.0: optional Browserless BAP public-page rendering.
- Assistant Runtime 0.4.66 and AI Workers/Evals/Evolution 0.1.103: Agent pin updates.
- Default installation is unchanged, including the required native Toolbox.
- `--with-browserless` installs the SDK and WebSocket transport from the pinned Agent lock into the managed Python environment. No local Chromium, credentials or automatic remote renderer trust.
- Native HTTP remains first; browser rendering is opt-in, bounded and requires a trusted public-only renderer network policy.
- See the Agent [public web documentation](https://github.com/rfdetoni/kitt-agent-cli/blob/main/docs/PUBLIC_WEB.md) for configuration.
- The Android APK is unchanged.
