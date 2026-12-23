# KITT 0.16.112

- Agent CLI 2.9.1, Assistant Runtime 0.4.84, AI Workers/Evals/Evolution 0.1.121.
- Shell persistente com stdin não interativo e canal de controle isolado; timeout e cancelamento explícitos sem alterar a política do sandbox.
- O início imediato de uma tarefa com modelo local pequeno não dispara mais uma chamada adicional de pré-aquecimento.
- [Benchmark atualizado](https://github.com/rfdetoni/kitt-agent-cli/blob/8c8c2fd8b83531d276b17b4acad7a49ffb775fd9/scripts/benchmark-models.sh): startup separado do TTFT, cache CUDA privado entre execuções, diagnósticos de ações, tempos entre chamadas e validação real do backend e das capacidades.
- KITT Inference 0.2.4 permanece independente, [revisão verificada](https://github.com/rfdetoni/kitt-inference/commit/e2a3289646ed87555a55dbb82c8533547193cec8): readiness do modelo, backend efetivo, fingerprint, capacidades, revisão do build e AVX2.
- Validação local: Agent 2.124 testes aprovados (15 skips por requisitos do ambiente), Inference 570 testes Rust aprovados em lib e endpoints, 12 ignorados, 5 testes do instalador e check portátil. Workers/Evals/Evolution: 38 testes aprovados; ecossistema: 110 aprovados. Assistant: 60 testes aprovados; testes de daemon e sandbox forte precisam de ambiente compatível. A latência CUDA e a conclusão de tarefas por modelos reais aguardam repetição na RTX 2060 do usuário.
