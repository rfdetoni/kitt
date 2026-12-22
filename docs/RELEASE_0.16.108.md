# KITT 0.16.108

- Reconhece sondagens literais do executável e flags de relatório Surefire, mantendo o escopo de teste e o código de saída real.
- O download aprovado é seguido da verificação offline; falhas de compilação/teste retornam ao item em vez de encerrar o objetivo.
- Checkpoints preservam diagnóstico e ações executadas, contabilizam uso real e interrompem repetições exatas da mesma falha.
- Agent CLI 2.7.5, Assistant Runtime 0.4.80, AI Workers/Evals/Evolution 0.1.117: locks e pins sincronizados. KITT Inference permanece 0.2.1.
