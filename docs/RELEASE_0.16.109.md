# KITT 0.16.109

- Corrige o deadlock da aprovação de uma tarefa automática no terminal local: o observador e a operação aprovada não disputam a mesma thread.
- O popup apresenta a ação autenticada e os parâmetros vinculados à aprovação. Preparar dependências com rede exige autorização pontual A/Y; G não é oferecido nessa ação.
- O tempo de espera da aprovação não esgota o orçamento temporal do contrato. O popup fecha após a autorização e a verificação original continua offline.
- Leituras repetidas e inalteradas recebem instrução explícita de avançar, sem alterar a política do sandbox.
- Agent CLI 2.7.6, Assistant Runtime 0.4.81, AI Workers/Evals/Evolution 0.1.118. KITT Inference permanece 0.2.1.
