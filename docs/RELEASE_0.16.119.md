# KITT 0.16.119

- Agent CLI 2.9.9, Assistant Runtime 0.4.91, AI Workers/Evals/Evolution 0.1.128: pins e locks sincronizados.
- Negocia a janela efetivamente carregada pelo KITT Inference em endpoint local confiável, com identidade e alias exatos; respeita limite explícito ou auto_context=false. Não expande contexto de outros serviços com valores de catálogo.
- Exclui `.kitt/`, `.kitt-router.json` e `.kitt-toolchain-cache/` da descoberta/indexação automática, preserva leituras explícitas autorizadas e migra entradas antigas uma vez. Baseline determinístico de tokens inalterado.
- Compacta resultados consumidos, protege o pedido original, o comando corrente e o resultado recente; retém saída completa com recibo/artefato seguro e não repete ações já concluídas. Se o contexto irredutível não comportar a evidência, sinaliza bloqueio recuperável em vez de sucesso falso.
- Regressão reproduzida na versão 2.9.8 com janela 4096: dois comandos e terceira chamada passam na 2.9.9, sem repetição e com evidência. Agent: 2283 testes e 153 subtestes aprovados, 14 skips e 15 gates locais aprovados; locks conferidos.
- Inference 0.2.9, distribuído independentemente, inclui Ouro1.4B CPU F32/F16 qualificado e `serve --ctx auto` para configurações suportadas; CI aprovado, 1015 testes Rust. GPU física requer validação; máximo calculado para a colocação suportada e margem disponível, não garantia de todos os modelos/backends.
