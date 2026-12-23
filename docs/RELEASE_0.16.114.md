# KITT 0.16.114

- Agent CLI 2.9.3, Assistant Runtime 0.4.86, AI Workers/Evals/Evolution 0.1.123. Pins e locks sincronizados.
- Mantém as melhorias de estabilidade e reparo delimitado do [KITT 0.16.113](RELEASE_0.16.113.md). O CI de 2.9.2 encontrou duas asserções dependentes do ambiente; foram corrigidas para comparar evidência estrutural e código Python semanticamente, preservando os gates de autorização, hash, alteração real e validação.
- Agent: 2176 testes e 151 subtestes aprovados com Ruff e Wasmtime instalados, 14 skips. O problema do teste de reparo foi reproduzido com Ruff: o arquivo correto foi formatado, mas o teste antigo exigia espaços idênticos. Workers/Evals/Evolution: 38 testes aprovados; teste de pins do Assistant: 2 aprovados. O ecossistema mantém os gates existentes.
- Inference 0.2.5 permanece em [revisão independente](https://github.com/rfdetoni/kitt-inference/commit/8a090357218702a4ed0e92763b74caecfadcfe4e), CI Linux/Windows aprovado.
- [Script de benchmark](https://github.com/rfdetoni/kitt-agent-cli/blob/63e359e52709478af38eed5907bb5a8ef2cd7a42/scripts/benchmark-models.sh): repetir com o mesmo hardware, pesos e cache; sucesso real da tarefa continua sendo medido por testes independentes, sem afirmar qualificação antecipada.
