# KITT 0.16.111

- Agent CLI 2.9.0, Assistant Runtime 0.4.83, AI Workers/Evals/Evolution 0.1.120.
- Comparações de harness isoladas no mesmo commit, com evidências estritas; evolução persistente da versão anterior preservada.
- Preparação Go com aprovação única, manifestos temporários e verificação offline. Diagnóstico .NET.
- Modelos Qwen3 pequenos recebem orçamento conservador; provedor nativo usa gramática de shell e métricas SSE quando suportadas.
- [Script de download e benchmark](https://github.com/rfdetoni/kitt-agent-cli/blob/bd2b0c48f52216d6fa321f5a3556820bc72a488c/scripts/benchmark-models.sh) com quatro GGUFs e SHA-256.
- KITT Inference 0.2.3 é componente independente, instalado separadamente em um servidor de inferência conforme o hardware. [Revisão verificada](https://github.com/rfdetoni/kitt-inference/commit/a895538fa15d9cc6db53a321aba626abf465776d).
- Sem alegação de ganho em GPU física. Kernels específicos, portas Metal/SYCL e famílias novas ainda requerem implementação e testes.

Validação local: Agent 2.117 testes aprovados, Inference 987, Workers 38, Assistant 67 testes compatíveis com o ambiente. Testes de IPC e sandbox forte precisam de ambiente com os recursos físicos/OS necessários.
