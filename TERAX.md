# VIGILES-IA

> **Contexto histórico:** este documento preserva a proposta inicial do projeto. As orientações atuais para agentes estão em `AGENTS.md` e `docs/project/agent-protocol.md`; o estado atual está em `docs/project/current-state.md`.

## Objetivo do projeto

Desenvolver um sistema de visão computacional para monitoramento de segurança do trabalho, inicialmente focado na identificação do uso de Equipamentos de Proteção Individual (EPIs).

O sistema deverá analisar imagens ou vídeo de câmeras, identificar pessoas, verificar os EPIs utilizados e registrar possíveis situações de não conformidade.

## Estado atual

Já existe uma implementação experimental anterior utilizando:

- Python
- Ultralytics YOLO
- PyTorch
- OpenCV
- ByteTrack
- Roboflow

Essa implementação anterior deve ser considerada um baseline e não deve ser apagada ou sobrescrita sem necessidade.

O novo desenvolvimento deverá priorizar:

- organização;
- reprodutibilidade;
- documentação;
- qualidade do dataset;
- validação adequada;
- experimentação controlada;
- separação entre visão computacional e regras de negócio.

## Arquitetura conceitual

Pipeline pretendido:

Camera / Video
→ Person Detection
→ Person Tracking
→ PPE Detection
→ Temporal Analysis
→ Compliance Engine
→ Event / Alert / Evidence

A arquitetura ainda poderá mudar conforme os experimentos.

## Regras para o agente

Antes de fazer alterações relevantes:

1. Leia este arquivo.
2. Analise a estrutura atual do projeto.
3. Consulte a documentação relacionada à funcionalidade.
4. Não faça mudanças arquiteturais grandes sem documentar a decisão.

Após implementar algo relevante:

1. Atualize a documentação correspondente.
2. Registre decisões arquiteturais importantes.
3. Registre experimentos de machine learning.
4. Registre problemas encontrados.
5. Não deixe conhecimento importante apenas na conversa com a IA.

## Documentação

A documentação persistente ficará em:

docs/

Estrutura pretendida:

docs/
- project/
- architecture/
- dataset/
- experiments/
- decisions/
- features/

## Experimentos de Machine Learning

Cada experimento deverá possuir documentação própria.

Registrar no mínimo:

- identificador do experimento;
- objetivo;
- versão do dataset;
- modelo utilizado;
- pesos iniciais;
- parâmetros de treinamento;
- número de épocas;
- resolução;
- batch size;
- hardware utilizado;
- Precision;
- Recall;
- mAP50;
- mAP50-95;
- métricas por classe;
- problemas encontrados;
- conclusão;
- próximo experimento sugerido.

Nunca substituir os resultados de um experimento anterior.

## Dataset

Mudanças no dataset devem ser versionadas conceitualmente.

Exemplo:

dataset-v1
dataset-v2
dataset-v3

O conjunto de teste não deve ser utilizado durante treinamento ou ajuste de hiperparâmetros.

Devemos evitar vazamento entre treino, validação e teste, principalmente quando imagens forem extraídas do mesmo vídeo.

## Princípio de desenvolvimento

Não otimizar prematuramente.

Primeiro criar um baseline reproduzível.

Depois medir.

Depois identificar os erros.

Somente então modificar modelo, dataset ou arquitetura.

## Git

Mudanças relevantes devem produzir commits claros.

Não incluir no Git:

- ambientes virtuais;
- caches;
- datasets grandes;
- pesos grandes de modelos;
- arquivos temporários;
- credenciais;
- API keys.

Nunca adicionar secrets ao repositório.