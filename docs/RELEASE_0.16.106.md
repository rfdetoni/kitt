# KITT 0.16.106

- Agent CLI 2.7.3 executa validadores elegíveis diretamente quando o modelo acrescenta um filtro literal de saída, preservando o código de saída original.
- Seletores de testes Maven são preservados; providers ausentes com coordenada reconhecida podem ser resolvidos com autorização de rede específica.
- A classificação de falhas de ambiente não depende de um pipeline que mascare o status do teste, e cópias/renomeações literais de artefatos em caches reconhecidos são rejeitadas.
- Assistant Runtime 0.4.78 e AI Workers/Evals/Evolution 0.1.115 acompanham a versão exata do Agent. O manifesto fixa os commits das sete componentes.
- Kitt Inference permanece na versão 0.2.1, com distribuição independente.
