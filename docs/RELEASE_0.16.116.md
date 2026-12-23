# KITT 0.16.116

- Agent CLI 2.9.5, Assistant Runtime 0.4.88, AI Workers/Evals/Evolution 0.1.125: pins e locks sincronizados.
- Rede padrão no shell de desenvolvimento autônomo, incluindo instalação e atualização de pacotes no workspace. O sandbox continua exigindo contenção forte e impede gravação direta fora do workspace; configurações offline, escopos restritos e gates independentes de validação permanecem protegidos.
- Caches e ferramentas locais persistem no workspace, inclusive antes da criação do manifesto. A instalação global do npm usa prefixo local ao workspace. O Compose habilita o perfil de rede apenas nos workers autorizados, não no broker.
- Use `KITT_AUTOPILOT_DELEGATE_NETWORK=false` para desabilitar rede automática; no Compose desabilite também `KITT_BROKER_ALLOW_NETWORK=false`. Utilize workspaces confiáveis.
- Validação: 2233 testes e 151 subtestes do Agent, 14 skips; checks críticos, locks e benchmarks offline aprovados. Teste real do npm em Bubblewrap instalado SemVer 7.7.3 em 3 s e executou seu CLI do prefixo local; escrita em arquivo externo de teste rejeitada. Workers: 38 testes aprovados. Assistant: 69 aprovados e 15 falhas idênticas reproduzidas no Agent 2.9.4 no mesmo ambiente (sockets e subtestes de goals).
