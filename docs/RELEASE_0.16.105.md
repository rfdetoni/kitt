# KITT 0.16.105

- O Agent CLI 2.7.2 incorpora as correções de 2.7.1 e evita a dupla verificação de operações delegadas de escrita, mantendo aprovação, escopo e rollback.
- A leitura por intervalo mantém os contratos de UTF-8, linhas e hashes, sem materializar todas as linhas como objetos Python.
- Implementações internas órfãs e duplicadas foram retiradas; os contratos de contexto mantêm os delimitadores de confiança.
- A preparação de dependências é um fluxo do host com aprovação única de rede e retomada offline, aplicável a receitas reconhecidas; falhas de outros toolchains não são repetidas automaticamente.
- Assistant Runtime 0.4.77 e AI Workers/Evals/Evolution 0.1.114 acompanham o Agent CLI 2.7.2. O instalador fixa os commits no manifesto.

O kitt-inference tem distribuição própria (0.2.1); a validação em GPU física continua dependente do hardware-alvo.
