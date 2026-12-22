# KITT 0.16.104

- O Agent CLI 2.7.0 edita símbolos inspecionados sem reformatar outras partes do arquivo. Valida os hashes do arquivo e do símbolo, registra desfazer e recusa caminhos sensíveis ou fora do escopo.
- O grafo do repositório permite selecionar testes Python afetados antes da verificação completa. Um teste focado aprovado não substitui a suíte exigida. O diagnóstico inclui somente contexto de código autorizado, limitado e com credenciais mascaradas.
- O Agent CLI pode comparar alternativas de dois modelos locais em resgates habilitados explicitamente, quando há isolamento e evidência suficientes. O exportador local de decisões não inclui código, prompts, diffs ou logs e não inicia treinamento.
- A qualificação de modelos pequenos compara execuções com o mesmo painel, checkpoint e ambiente declarado. A seleção de 1 entre 40 testes no fixture sintético mede trabalho evitado, não latência em produção.
- Os módulos especializados são carregados sob demanda. A verificação local de inicialização do Agent carregou 280 módulos do KITT, abaixo do limite de 300; o número não representa tempo de inicialização.
- Assistant Runtime 0.4.75 e AI Workers/Evals/Evolution 0.1.112 acompanham o Agent CLI 2.7.0. Os locks de Assistant Runtime, Evals e Evolution fixam exatamente o mesmo commit do Agent que o instalador.

O instalador usa o `ecosystem.release.json` para fixar os commits. O [kitt-inference 0.2.0](https://github.com/rfdetoni/kitt-inference/commit/7fc2f6562f00c3d8ed4439f2b6c5895dfdf6a389) tem distribuição própria e não é requisito da instalação. Benchmarks com modelos reais, CUDA e avaliação de ganhos de desempenho dependem de execução no hardware-alvo.
