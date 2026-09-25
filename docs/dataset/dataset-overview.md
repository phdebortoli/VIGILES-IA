# Visão geral dos datasets

## Estrutura atual

- `dataset/helmet_vest/` e `dataset/no-helmet_vest/`: fontes do baseline antigo.
- `dataset/combined/`: conjunto derivado dessas duas fontes por `prepare_dataset.py`.
- `data/external/`: nove datasets externos declarados em `configs/external-datasets.yaml`, ainda separados do baseline.

Cada conjunto possui um `data.yaml`. Os arquivos originais devem ser preservados durante a auditoria.

## Levantamento estrutural preliminar

Conferência estrutural confirmada pela execução do notebook `notebooks/01_dataset_audit.ipynb` em 2026-09-25. As versões conferem com `configs/external-datasets.yaml`. Cada número de imagens corresponde ao mesmo número de arquivos `.txt` por nome-base no respectivo split; nenhuma imagem tinha zero bytes. Isso não valida o conteúdo das imagens ou das anotações.

| Dataset | Versão | Classes | Treino | Validação | Teste | Labels vazias |
|---|---:|---:|---:|---:|---:|---:|
| site-safety-deficiency | 10 | 31 | 276 | 25 | 12 | 0 |
| height-safety-monitoring | 1 | 6 | 11.192 | 1.584 | 1.442 | 0 |
| construction-site-safety | 30 | 25 | 521 | 114 | 82 | 52 |
| eye-protection | 7 | 2 | 17.600 | 1.256 | 627 | 20 |
| safety-gloves | 5 | 2 | 9.448 | 676 | 335 | 478 |
| safety-vests | 1 | 2 | 2.727 | 779 | 389 | 0 |
| safety-harness | 1 | 2 | 2.004 | 179 | 91 | 5 |
| hard-hats | 6 | 2 | 13.782 | 3.962 | 2.001 | 301 |
| ppe-combined | 8 | 14 | 30.765 | 8.814 | 4.423 | 1.190 |
| **Total** | — | — | **88.315** | **17.389** | **9.402** | **2.046** |

São 115.106 imagens e 115.106 arquivos de label ao todo. As quatro células de código foram executadas sem erro. Em todos os 27 splits, o notebook encontrou zero imagens sem label, zero labels sem imagem, zero nomes-base repetidos de imagens dentro do mesmo split e zero imagens de tamanho zero. As nove declarações `nc` e os metadados de origem conferem com a configuração.

As 2.046 labels vazias representam 1,78% dos arquivos de label. Elas se concentram em `ppe-combined` (1.190), `safety-gloves` (478) e `hard-hats` (301). Proporcionalmente, `construction-site-safety` tem a maior taxa: 52 de 717 (7,25%). Uma label vazia pode representar uma imagem negativa válida; não deve ser corrigida ou excluída sem inspeção.

Os conjuntos têm tamanhos e classes muito diferentes: `ppe-combined` contém 44.002 imagens, enquanto `site-safety-deficiency` contém 313. Nomes como `helmet` e `Hardhat`, ou `person`, `human` e `body`, não representam automaticamente a mesma anotação. Não combinar IDs de classe diretamente.

Esta primeira etapa não abriu as imagens nem leu o conteúdo das labels; `duplicate_image_stems` verificou apenas nomes-base repetidos dentro de cada split. A auditoria posterior de formatos, coordenadas, integridade das imagens e hashes está registrada em [[2026-09-25-auditoria-qualidade-datasets]].

## Política de Git

O `.gitignore` impede novas inclusões de `data/external/`, `data/raw/`, `data/processed/`, imagens, labels e caches do `dataset/` antigo. Os arquivos `data.yaml` do baseline continuam elegíveis para versionamento. A origem e a versão dos nove datasets externos ficam registradas em `configs/external-datasets.yaml`.

No momento desta revisão, o Git já rastreia 33.218 imagens, 33.218 labels, quatro caches e três arquivos `data.yaml` em `dataset/`. O `.gitignore` não retira arquivos que já estão no histórico ou no índice. Eles foram mantidos nesta etapa para preservar o baseline e sua reprodução; a retirada do Git deve ser tratada separadamente, após definir como obter e validar esses dados em uma nova cópia do projeto. Essa retirada não exige apagar os arquivos locais nem reescrever o histórico.

## Próxima verificação

O notebook `notebooks/02_dataset_quality_audit.ipynb` foi executado. O relatório [[2026-09-25-auditoria-qualidade-datasets]] registra as verificações de labels, imagens e hashes. O notebook `notebooks/03_duplicate_conflict_review.ipynb` foi executado e seus achados estão em [[2026-09-25-revisao-conflitos-splits]]. Os notebooks 04 a 06 foram executados e seus resultados estão em [[2026-09-25-validacao-complementar-datasets]]: 44 labels vazias foram amostradas sem decisão manual registrada, 7.950 pares não idênticos foram priorizados por semelhança e 98 entradas independentes de classe ainda precisam de mapeamento. Antes de combinar ou treinar, interpretar labels vazias e analisar imagens semelhantes que não tenham bytes idênticos. Planejar novos splits por grupos de imagens, preservando fontes e testes.
