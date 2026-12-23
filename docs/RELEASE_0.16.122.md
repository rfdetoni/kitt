# KITT 0.16.122

- Agent CLI 2.9.12, Assistant Runtime 0.4.94, AI Workers/Evals/Evolution 0.1.131: pins e locks sincronizados.
- Preserva objetivos curtos originais do usuário, incluindo versões explícitas, nos itens do contrato e nas retomadas. Orientações de descompilação ficam restritas às solicitações correspondentes.
- Descoberta de projeto via repo.list ignora metadados internos. O host observa diretórios sem arquivos de projeto e redireciona inspeções automáticas irrelevantes, sem reescrever scripts, retirar permissões de leituras explícitas ou enfraquecer o sandbox.
- Reconhece consultas de registro misturadas com sondagens literais de ambiente e alternativas condicionais para controle de progresso, sem tratá-las como evidência de versões completas. Orienta o resolvedor de dependências e interrompe consultas repetidas, inclusive intercaladas, sem limitar consultas novas necessárias.
- Log real de reteste: 81 ações com rede habilitada, 37 comandos referindo metadados internos e 38 consultas npm, sem scaffold concluído. A regressão simulada executou uma consulta e uma gravação real de manifesto mantendo Angular 21; não comprova a conclusão pelo modelo na GPU do usuário.

- Validação local do Agent: 2391 testes aprovados, 153 subtestes, 14 skips e 15 gates; baseline determinístico preservado.
