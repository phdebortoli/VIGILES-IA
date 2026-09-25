# VIGILES-IA - Overview

## Objetivo

Desenvolver um sistema de visão computacional para monitoramento de segurança do trabalho, inicialmente focado na identificação do uso de Equipamentos de Proteção Individual.

## Problema

Empresas precisam monitorar o uso correto de EPIs em ambientes de risco.

O sistema pretende utilizar câmeras e visão computacional para identificar pessoas, verificar os EPIs utilizados e registrar possíveis situações de não conformidade.

## Estado atual

Existe uma implementação experimental com YOLO, OpenCV, PyTorch e ByteTrack, preservada como baseline. O ambiente Python, Jupyter e a GPU estão configurados. Nove datasets externos foram baixados para `data/external/` e permanecem separados do baseline. O inventário e as auditorias de qualidade e duplicações exatas em `notebooks/` foram executados em 2026-09-25. As imagens são legíveis e as labels passaram nas verificações sintáticas, mas há imagens idênticas entre splits e fontes, muitas com conjuntos de classes diferentes. A busca de imagens semelhantes levantou candidatos, mas a revisão semântica e a curadoria continuam pendentes. Consulte [[2026-09-25-auditoria-qualidade-datasets]], [[2026-09-25-revisao-conflitos-splits]], [[2026-09-25-validacao-complementar-datasets]], [[current-state]] e [[dataset-overview]].

## Próximas etapas

1. Revisar manualmente as amostras de labels vazias e confirmar candidatos de imagens semelhantes entre splits.
2. Definir as classes-alvo e registrar as decisões de mapeamento e curadoria.
3. Criar uma nova versão dos dados, preservando os originais e separando grupos de origem entre splits.
4. Repetir a auditoria e só então planejar treinamento e avaliação reproduzíveis.