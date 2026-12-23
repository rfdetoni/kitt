# KITT 0.16.117

- Agent CLI 2.9.6, Assistant Runtime 0.4.89, AI Workers/Evals/Evolution 0.1.126: pins e locks sincronizados.
- Recuperação seletiva de tarefas: testa a primeira correção antes de consultar a segunda LLM, automático apenas com perfis pequenos distintos e confiáveis em loopback literal, e mantendo todos os gates de segurança, autorização, orçamento e verificação offline.
- Evolução orientada a tarefas verificadas por minuto, duração, chamadas, tokens, ferramentas e falhas, com evidência e rollback; histórico preservado.
- npm usa configuração isolada e gravável no HOME temporário do worker; recuperação controlada pelo host conserva configuração selada. Instalação e resolução pelo prefixo local verificadas. Nenhum sudo ou escrita externa implícita.
- Validação Agent: 2251 testes e 151 subtestes aprovados, 14 skips e 15 gates locais aprovados; locks conferidos. KITT Inference, distribuído independentemente, publicou 0.2.8 com cinco famílias novas e 1008 testes Rust aprovados. GPU física requer validação individual.
- Installer: 110 testes e 10 subtestes aprovados; sete pins confirmados nas mains. O teste isolado do Assistant reproduziu as mesmas 15 falhas de ambiente do release anterior (69 aprovados), sem evidência de nova regressão; CI de plataforma ainda necessário.
