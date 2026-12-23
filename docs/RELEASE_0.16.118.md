# KITT 0.16.118

- Agent CLI 2.9.7, Assistant Runtime 0.4.90 e AI Workers/Evals/Evolution 0.1.127: pins e locks sincronizados.
- O guard de conclusão não exige implementação nem testes durante um turno em modo plan. O planejador de contratos continua validando a estrutura da proposta, e os turnos de execução mantêm as verificações de workspace, sandbox e resultados reais.
- Regressão reproduzida na versão anterior: a mesma proposta era solicitada novamente, porque o guard exigia pastas e builds antes da execução. Com a correção, os cenários de plano explícito e planejador sem ferramentas concluem com uma chamada, sem abrir mão de verificação na execução.
- Agent: 2252 testes e 153 subtestes aprovados, 14 skips. Gates locais de release aprovados. Locks e pins conferidos.
