# KITT 0.16.110

- Adaptação automática por modelo e tipo de tarefa: variantes pré-definidas são comparadas com resultados reais e verificações independentes. Sem chamadas adicionais à LLM para selecionar a estratégia.
- Histórico de evolução versionado e persistente em KITT_HOME, fora da instalação. Dados incompatíveis ou corrompidos não são sobrescritos.
- Seleção automática com orçamento, comparação de qualidade, latência, chamadas e tokens; regressões voltam ao baseline.
- `kitt evolve adaptive` mostra o aprendizado; `kitt evolve auto` prepara uma skill candidata com modelos locais. Staging opcional em segundo plano via `KITT_EVOLUTION_AUTO_STAGE=1`, com limite diário.
- Mudanças de texto geradas por modelo exigem promoção explícita e permitem rollback com hash exato. Sandbox e autorizações permanecem inalterados.
- Agent CLI 2.8.0, Assistant Runtime 0.4.82, AI Workers/Evals/Evolution 0.1.119.
