# KITT 0.16.121

- Agent CLI 2.9.11, Assistant Runtime 0.4.93, AI Workers/Evals/Evolution 0.1.130: pins e locks sincronizados.
- Consultas literais a metadados de registros são contabilizadas como observações para detectar repetição no mesmo turno e entre checkpoints. A classificação não concede permissões, rede ou aprovação; caches podem ser escritos e o sandbox continua obrigatório.
- Erros de versão inexistente explicitamente identificados pelo npm recebem instrução determinística para consultar o intervalo do mesmo pacote, sem adivinhar versões adjacentes. Não confunde ausência de versão com problemas de autorização; versões exigidas pelo usuário continuam fixadas.
- Compactação determinística de resultados completos de versões, por pacote/intervalo, retém as versões realmente observadas e o conteúdo integral no artefato. Não presume versões iguais entre pacotes nem compatibilidade de dependências.
- Reprodução do log de teste: 44/44 consultas de metadados reconhecidas, 6 versões inexistentes tipadas, 12→4 chamadas no cenário simulado, 734→75 tokens estimados em uma lista real de versões (89,8%). Não é uma medição de conclusão de tarefas em GPU física.
- Agent: 2348 testes, 153 subtestes aprovados, 14 skips; 15 gates locais aprovados, baseline determinístico de tokens inalterado, locks conferidos.
