# KITT ecosystem 0.16.92
- Agent CLI 2.2.1: `df1d5d429cf4f58cd1802d61eefc001e6f30d7e6`, mandatory native Toolbox in standalone POSIX and Windows installers.
- Assistant Runtime 0.4.63: `00a98837d557ae3faed48a5f859c73aa004106bc`.
- AI Workers, Evals and Evolution 0.1.100: `6a1232fd1fc3619ba5c5a43b0aa50841e86ccb9b`.
- Android APK 0.1.9: `5c4bc26f50a402ec7becf6c29273bb5901f00f1e`, updated Agent pin (Android native runtime requirements unchanged).
- The minimum desktop installation requires Agent CLI, Protocol, Memory and Toolbox. Rust/Cargo 1.90+ and a native build toolchain are required; the installer refuses portable Agent installs and verifies the Rust engine before committing the runtime.
- Protocol, Memory, Toolbox and Reverse Proxy pins are unchanged.
