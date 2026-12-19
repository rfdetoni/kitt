# KITT ecosystem 0.16.93

- Agent CLI 2.3.0: `801e7faf48b78567cb794cf77412db18bc639249`.
- Assistant Runtime 0.4.64: `0bf9e1ac2a8b95ba7cfdd41bdc5f3765b6152343`.
- AI Workers, Evals and Evolution 0.1.101: `be74497ce0e6aa954925ca796958ee9c34593ca1`.
- Android APK source 0.1.10: `b204033d667caec121842c3ae1857f360f0eb9d7`; binary validation is separate.
- Mandatory native Toolbox, Protocol, Memory and Reverse Proxy pins remain unchanged.

The desktop agent supports automatic deterministic-first decisions, optional separate decision and escalation roles, conservative progressive graph context, local scope classification and bounded per-session decision reuse. No new user-facing tool calls are required.

Agent Python 3.14.3 suite: 1641 passed, 13 skipped, 145 subtests, before the final additional anti-replay test (targeted suite passed). On a small repeated-intent sample using real Qwen2.5-0.5B-Instruct Q4_K_M CPU inference, optimized decisions used 4 instead of 12 requests, 373 instead of 4582 prompt tokens and 1.392 instead of 9.200 seconds. Both configurations preserved 12/12 intent labels; graph scope prediction remains imperfect. This is not an end-to-end coding benchmark. See the Agent CLI decision documentation and benchmark fixture for reproduction.

Assistant daemon socket tests require an environment permitting Unix-domain sockets; Android binaries and a live distributed KITT Inference deployment were not validated here.
