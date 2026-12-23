# KITT 0.16.120

- Agent CLI 2.9.10, Assistant Runtime 0.4.92, AI Workers/Evals/Evolution 0.1.129: pins e locks sincronizados.
- Contratos autônomos de desenvolvimento criados pelo host recebem autorização de rede quando a política atual permite, inclusive instalação de pacotes em prefixos locais. A autorização padrão depende de marcador reservado do host (ausência não concede rede), não é herdada por filhos e respeita revogação, modo offline/local-only e validação FINAL offline. Contratos antigos não recebem elevação automática.
- Bubblewrap ou worker contido continuam obrigatórios para as operações; no perfil workspace-write+network, rede ativa não libera gravações fora do workspace. Autorização de escrita externa permanece específica.
- Falhas de dependências/compilação/testes mascaradas por pipeline e eco de status não contam como sucesso; diagnóstico tipado e status original preservados, retentativas equivalentes sem progresso bloqueadas. Nenhum comando é reescrito nem ganha autoridade adicional.
- Smoke real: npm view e instalação is-number@7.0.0 em Bubblewrap forte com rede ativa passaram; tentativa de escrita em arquivo externo de teste rejeitada, conteúdo intacto. Validação offline testada por contratos/mocks; indisponível no host cloud desta etapa.
- Agent: 2303 testes e 153 subtestes aprovados, 14 skips; 15 gates locais aprovados. Baseline determinístico de tokens inalterado; locks conferidos.
