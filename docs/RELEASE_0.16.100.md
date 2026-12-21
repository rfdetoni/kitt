# KITT 0.16.100

- Agent CLI 2.5.5: no POSIX compatível, a leitura direta de arquivos de texto comuns fora da pasta de trabalho não pede confirmação. A primeira alteração de um arquivo externo existente pede aprovação persistente para aquele arquivo e aquela pasta de trabalho. Arquivos protegidos e links simbólicos continuam bloqueados.
- A configuração opcional `KITT_GOAL_RESCUE_PROFILE` habilita uma segunda opinião para certos erros de código quando um item para de avançar. O modelo original pode tentar novamente uma única vez; a validação continua a cargo do host.
- Assistant Runtime 0.4.71 e AI Workers/Evals/Evolution 0.1.108: versões, locks e pins sincronizados.
