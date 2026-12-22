# KITT 0.16.107

- A/Y autoriza a ação exibida no popup. G seleciona Allow-all apenas onde disponível.
- Atalhos indisponíveis são rejeitados com mensagem no próprio popup; nenhum escopo amplo é concedido implicitamente.
- O daemon confirma a aprovação exata antes de executar a preparação de dependências em segundo plano, sem bloquear a resposta do popup. A execução continua governada, cancelável e validada offline.
- Agent CLI 2.7.4, Assistant Runtime 0.4.79 e AI Workers/Evals/Evolution 0.1.116 têm versões, locks e pins sincronizados. KITT Inference permanece 0.2.1.
