# Estado Atual do Projeto

## Fase atual

Inventário, qualidade e duplicações exatas auditados; labels vazias, imagens semelhantes, semântica de classes e curadoria pendentes.

## Objetivo atual

Concluir a revisão de labels vazias, imagens semelhantes e classes de origem; depois planejar uma nova versão de dataset sem vazamento entre splits, antes de qualquer novo treinamento.

## Ambiente de desenvolvimento

- Python 3.12.2
- PyTorch 2.14.0+cu130
- CUDA disponível
- GPU NVIDIA GeForce RTX 3060 Laptop GPU
- 6 GB de VRAM
- Ultralytics 8.4.161
- Jupyter configurado
- Ambiente virtual `.venv` configurado
- Execução do YOLO em GPU validada
- Dependências locais conferidas em 2026-09-25; `inference-sdk` ainda não está instalado na `.venv`

## Baseline atual

Existe uma implementação experimental funcional para detecção de EPI.

Principais componentes existentes:

- `local_webcam.py`
- `train_model.py`
- `prepare_dataset.py`
- `roboflow_api.py`

O baseline atual utiliza:

- YOLO;
- PyTorch;
- OpenCV;
- ByteTrack;
- detecção de pessoas;
- detecção de EPIs;
- registro de eventos;
- salvamento de imagens de evidência.

## Classes do baseline atual

O modelo atual trabalha com as seguintes classes:

- `boots`
- `gloves`
- `goggles`
- `helmet`
- `no-boots`
- `no-gloves`
- `no-goggles`
- `no-helmet`
- `no-vest`
- `vest`

Essa estrutura de classes pertence ao baseline e ainda poderá ser revista futuramente.

## Datasets externos

Os nove datasets declarados em `configs/external-datasets.yaml` estão presentes em `data/external/`, separados do baseline. A conferência estrutural encontrou 115.106 imagens, 115.106 arquivos de label e correspondência por nome em todos os splits. Há 2.046 labels vazias, que podem representar imagens negativas e precisam ser avaliadas na auditoria. A decodificação das imagens e a sintaxe/geometria das labels foram verificadas; a correção semântica e a qualidade dos splits ainda exigem análise.

Os notebooks `notebooks/01_dataset_audit.ipynb`, `notebooks/02_dataset_quality_audit.ipynb` e `notebooks/03_duplicate_conflict_review.ipynb` foram executados e salvos sem erros. Nos 12 diretórios de dataset há 148.324 imagens decodificadas, sem arquivos ilegíveis ou linhas de label rejeitadas pelo validador. Foram encontrados 1.472 grupos únicos de imagens idênticas entre splits do mesmo dataset, principalmente em `ppe-combined` (1.440). Há 29.141 grupos compartilhados por datasets externos. O notebook 03 contabilizou 1.502 grupos por dataset com imagem idêntica entre splits: 1.440 em `ppe-combined`, 30 em `helmet_vest`, 30 cópias derivadas em `combined` e dois em `safety-harness`. Em `ppe-combined`, 1.408 grupos têm conjuntos de classes diferentes nas labels. Foram levantadas 8.068 pistas adicionais por nome de origem entre splits, ainda sem confirmação visual. Consulte `docs/artifacts/2026-09-25-auditoria-qualidade-datasets.md` e `docs/artifacts/2026-09-25-revisao-conflitos-splits.md` para métodos, exemplos e limitações.

O `.gitignore` impede novas inclusões desses downloads. Os dados do baseline já rastreados pelo Git permanecem no índice; sua retirada depende de um meio reproduzível de obtê-los em uma nova cópia do projeto. A configuração das fontes e o script de download passam a ser versionados neste conjunto de mudanças. Consulte `docs/dataset/dataset-overview.md`.

## Problemas conhecidos

Até o momento foram identificados os seguintes pontos que precisam de análise:

- `site-safety-deficiency` e o baseline `helmet_vest`/`combined` misturam detecção e segmentação;
- algumas classes possuem quantidade de exemplos muito inferior a outras;
- há forte desbalanceamento entre classes;
- o modelo atual mistura classes de presença de EPI e ausência de EPI;
- foram confirmadas imagens com bytes idênticos entre treino, validação e teste;
- alguns exemplos de imagens idênticas em splits diferentes têm labels divergentes;
- 2.046 labels vazias ainda precisam de inspeção amostral mais ampla;
- o processo atual de treinamento ainda precisa ser tornado completamente reproduzível;
- a avaliação dos modelos ainda precisa ser padronizada;
- as classes dos nove datasets externos ainda precisam ser comparadas antes de qualquer combinação.

## Próxima tarefa

Executar e salvar, em ordem, `notebooks/04_empty_label_review.ipynb`, `notebooks/05_near_duplicate_review.ipynb` e `notebooks/06_class_mapping_review.ipynb`. Depois, analisar os resultados, registrar decisões de classes e planejar uma nova versão do dataset com splits por grupos de origem. Não alterar os dados originais antes dessa decisão.

## Não fazer ainda

Enquanto a auditoria do dataset não estiver concluída:

- não iniciar novos treinamentos;
- não alterar as classes;
- não alterar os splits do dataset;
- não apagar datasets antigos;
- não apagar modelos baseline;
- não substituir resultados de experimentos anteriores;
- não alterar significativamente a arquitetura de inferência.

## Próxima etapa após a auditoria

Após a auditoria do dataset, deverá ser decidido:

1. se o dataset atual pode ser aproveitado;
2. quais dados precisam ser corrigidos ou removidos;
3. se será necessária uma nova versão do dataset;
4. se as classes atuais devem ser mantidas;
5. qual modelo será utilizado no novo baseline;
6. como será estruturado o processo de validação.

## Fonte de verdade

Este arquivo representa o estado atual resumido do projeto.

Ele deve ser atualizado sempre que houver uma mudança relevante na fase, no objetivo, nos principais problemas conhecidos ou na próxima tarefa.

Para detalhes específicos, consultar a documentação correspondente em `docs/`.