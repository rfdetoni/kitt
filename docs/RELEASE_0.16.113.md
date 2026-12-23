# KITT 0.16.113

- Agent CLI 2.9.2, Assistant Runtime 0.4.85, AI Workers/Evals/Evolution 0.1.122.
- Contexto compacto e contrato shell sem exemplos executáveis ambíguos; bloqueio de conclusões prematuras, confirmação de alterações reais e recuperação delimitada.
- Reparo opcional no mesmo modelo para um arquivo fonte pequeno e nomeado, com conteúdo estruturado, hash original e escrita pelo fluxo autorizado. O sandbox permanece inalterado.
- [Benchmark](https://github.com/rfdetoni/kitt-agent-cli/blob/10fadd78f5e96c48cbdd468acf6230b725667d48/scripts/benchmark-models.sh): validação independente de todos os cenários, efeitos nos arquivos, respostas repetidas e diagnósticos sem expor conteúdo arbitrário.
- KITT Inference 0.2.5, [revisão independente](https://github.com/rfdetoni/kitt-inference/commit/8a090357218702a4ed0e92763b74caecfadcfe4e): geração determinística GPU e slots respeita as penalidades de repetição configuradas; o caminho rápido continua quando não há penalidades.
- Validação local: Agent 2175 testes e 151 subtestes aprovados (15 skips); Inference 623 testes Rust aprovados, 12 ignorados, check portátil. Workers/Evals/Evolution 38 testes aprovados; ecossistema 110 testes e 10 subtestes aprovados. O Assistant passou em 69 testes e apresentou as mesmas 15 falhas de IPC/sandbox também reproduzidas na versão anterior neste ambiente.
- Diagnóstico de geração com o Qwen3 0.6B Q4_K_M real: reproduzidos 9 tokens copiando o exemplo antigo. O reparo delimitado produziu a adição correta com 176 tokens de entrada e 27 de saída. Isso não comprova a execução integral das cinco tarefas nem paridade GPU; a validação física continua necessária.
