# Auditoria de qualidade dos datasets — 2026-09-25

## Objetivo e escopo

Analisar, sem alterar os arquivos originais, os nove datasets externos em `data/external/` e os três diretórios do baseline em `dataset/` (`helmet_vest`, `no-helmet_vest` e `combined`). O `combined` é derivado das duas fontes antigas e não representa dados independentes.

O notebook `notebooks/02_dataset_quality_audit.ipynb` foi executado e salvo com as seis células de código concluídas, sem erros. A análise complementar de hashes detalhou as coincidências por dataset e split. Os resultados abaixo são contagens de arquivos e anotações, não métricas de desempenho de modelo.

## Resultados de integridade

- **148.324 imagens e 148.324 labels** em 12 diretórios e 36 splits. Todos os nomes-base possuem par correspondente; não há nomes-base de imagem repetidos dentro do mesmo split.
- **Zero imagens ilegíveis** após decodificação completa e zero falhas de leitura durante o cálculo de SHA-256.
- **Zero linhas rejeitadas** pela verificação de ID de classe, formato numérico, coordenadas normalizadas e geometria de caixas ou polígonos. Isso não comprova que o objeto certo foi anotado.
- Nos nove datasets externos há **318.826 linhas de anotação**: 318.545 caixas e 281 polígonos. Os polígonos estão em `site-safety-deficiency`, que mistura os dois formatos nos três splits.
- O baseline soma **121.958 linhas**, incluindo a cópia `combined`: 121.850 caixas e 108 polígonos. Os 54 polígonos de `helmet_vest` aparecem novamente em `combined`; ambos misturam detecção e segmentação.
- Existem **2.046 labels vazias** nos datasets externos (1,78%); o baseline não apresentou labels vazias. Quatro amostras visuais examinadas eram exemplos negativos plausíveis, mas não validam todas as 2.046. Não há motivo para exclusão automática.
- O notebook contou **quatro linhas de anotação repetidas**: duas em arquivos de `helmet_vest/train/labels/` e as duas cópias correspondentes em `combined/train/labels/`. Os exemplos de origem são `Video2_167_jpg.rf.b464747185f18081cb8965bc2c23f0ee.txt` e `Video2_167_jpg.rf.d8b679742262121e1f2d11e7fab712af.txt`.

## Duplicações exatas e vazamento potencial

As 148.324 posições de imagem correspondem a **98.786 hashes SHA-256 distintos**. Há **45.556 grupos** com bytes idênticos em mais de uma posição. Grande parte da repetição decorre de `combined` ser uma cópia derivada e de datasets externos compartilharem imagens; o número total de grupos duplicados, isoladamente, não indica erro.

O notebook encontrou **1.472 grupos únicos** com a mesma imagem em mais de um split do mesmo dataset. O detalhamento é:

| Dataset | Grupos entre splits | Interpretação |
|---|---:|---|
| `ppe-combined` | 1.440 | Vazamento potencial no próprio dataset externo. |
| `safety-harness` | 2 | Vazamento potencial no próprio dataset externo. |
| `helmet_vest` | 30 | Vazamento potencial no baseline de origem. |
| `combined` | 30 | Herda as repetições de `helmet_vest`; não somar como novos grupos independentes. |

Em `ppe-combined`, os 1.440 grupos se distribuem entre `train`/`valid` (894), `train`/`test` (435) e `valid`/`test` (111). Em um exemplo confirmado, os arquivos `frame1317_jpg.rf.7d3c457d34e340bfc0329b7d2a0ae83d.jpg` em treino e `frame1317_jpg.rf.5b9a8ee2d7f104f55bc8d21d43afdbb3.jpg` em validação têm bytes idênticos, mas labels diferentes: uma linha de classe 2 e outra de classe 6. No `data.yaml` desse dataset, elas correspondem a `Goggles` e `NO-Gloves`. No baseline, uma imagem `AightOne0029` idêntica em treino e teste tem uma linha de anotação no treino e seis no teste. Esses exemplos exigem inspeção antes de escolher uma anotação.

Também há **29.141 grupos únicos** compartilhados por dois ou mais datasets externos. Os maiores cruzamentos são:

| Par de datasets externos | Grupos idênticos | Grupos em splits diferentes |
|---|---:|---:|
| `hard-hats` / `ppe-combined` | 19.742 | 1.319 |
| `eye-protection` / `ppe-combined` | 6.283 | 122 |
| `safety-gloves` / `ppe-combined` | 3.373 | 123 |
| `eye-protection` / `safety-gloves` | 251 | 122 |

Um grupo pode aparecer em mais de um par, portanto as linhas da tabela não devem ser somadas para obter um total único. A sobreposição de `hard-hats` com `ppe-combined` é quase total em relação às 19.745 imagens de `hard-hats`. As divisões atuais não podem ser simplesmente reunidas: a mesma imagem poderia entrar em treino por uma fonte e em validação ou teste por outra.

## Distribuição de classes e interpretação

Os nomes e significados das classes variam entre fontes. `helmet` e `Hardhat`, assim como `person`, `human` e `body`, precisam de mapeamento semântico antes de qualquer combinação; os IDs numéricos não são intercambiáveis.

Há classes muito raras em datasets multiclasse: `site-safety-deficiency` tem `shoring` com uma instância, `no-plank` com duas e `no-lifeline-h` com quatro, enquanto `no-vest` tem 146. Em `construction-site-safety`, `bus` aparece uma vez e `Person` 1.148 vezes. A raridade deve ser avaliada em relação às classes que o novo modelo realmente pretende detectar.

## Limites e próximos passos

O SHA-256 só encontra cópias com bytes exatamente iguais. Imagens redimensionadas, recomprimidas ou frames vizinhos podem causar vazamento sem aparecer nesta contagem. A validação das labels foi sintática e geométrica; não avaliou visualmente se cada caixa, polígono ou classe está correto. A inspeção de quatro labels vazias é apenas uma amostra.

1. Definir as classes e o uso pretendido de cada fonte antes de combinar dados.
2. Inspecionar as imagens repetidas entre splits, sobretudo as que possuem labels divergentes, e revisar amostras de labels vazias e formatos mistos.
3. Criar uma nova versão de dataset com grupos de imagens iguais no mesmo split, preservando a origem e sem usar o teste para decisões de treinamento. Considerar também vídeos e imagens semelhantes.
4. Reexecutar a auditoria após a curadoria; só então comparar treinamentos e métricas.

Nenhum dataset, split, modelo ou resultado anterior foi modificado nesta análise.
