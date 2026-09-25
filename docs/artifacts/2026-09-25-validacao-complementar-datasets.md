# Validação complementar dos datasets — 2026-09-25

## Escopo

Análise das execuções salvas de `notebooks/04_empty_label_review.ipynb`, `notebooks/05_near_duplicate_review.ipynb` e `notebooks/06_class_mapping_review.ipynb`. Todas as células de código terminaram sem erro. Os resultados abaixo são inventários e candidatos de revisão, não uma decisão de curadoria ou uma métrica de desempenho de modelo. Nenhum dataset, split, label ou modelo foi alterado.

## Notebook 04 — labels vazias

O notebook encontrou **115.106 imagens externas e 2.046 labels vazias**, reproduzindo a contagem da auditoria inicial. As maiores concentrações absolutas estão em `ppe-combined` (1.190), `safety-gloves` (478), `hard-hats` (301), `construction-site-safety` (52), `eye-protection` (20) e `safety-harness` (5). Os outros três datasets externos não têm labels vazias.

Foi gerada uma amostra reprodutível de **44 imagens**, com até três exemplos por dataset e split que contém labels vazias. As seis folhas de contato estão salvas no notebook. Na inspeção visual exploratória, várias imagens de `hard-hats`, `ppe-combined` e `safety-gloves` mostram paisagens ou ambientes internos sem trabalhador ou EPI aparente. Amostras de `safety-harness` incluem capacetes sem pessoa usando arnês. Esses casos podem ser negativos válidos para a tarefa específica, embora a adequação do domínio ainda deva ser avaliada. Algumas cenas industriais de `eye-protection` têm trabalhadores pequenos, cuja anotação não pode ser julgada na miniatura.

O dicionário `REVISOES` permaneceu vazio: **0 de 44 amostras receberam decisão manual registrada**. A observação acima não substitui a revisão com classes-alvo e regras de anotação definidas. Não excluir nem preencher automaticamente as 2.046 labels.

## Notebook 05 — imagens semelhantes entre splits

Foram indexadas as **148.324 posições de imagem**. Há **9.215 grupos por nome de origem** que aparecem em mais de um split; esse conjunto inclui cópias exatas e, portanto, não é comparável diretamente aos 8.068 grupos de mesmo nome com bytes diferentes do notebook 03.

O dHash foi calculado para **33.647 arquivos**, sem erro de leitura. Na comparação de pares dentro do mesmo nome de origem, com distância dHash de no máximo 6, foram descartados **1.501 pares de bytes exatamente iguais** já conhecidos e restaram **7.950 pares de arquivos diferentes** para revisão. São pares, não 7.950 imagens únicas ou vazamentos confirmados. Dois grupos de nome foram truncados pelo limite de 30 arquivos por grupo, então a busca não cobre todos os pares possíveis. O método também não encontra imagens semelhantes com nomes de origem diferentes.

| Dataset | Pares não idênticos priorizados | Origens distintas |
|---|---:|---:|
| `combined` (derivado) | 2.308 | 700 |
| `helmet_vest` | 2.103 | 553 |
| `ppe-combined` | 2.102 | 1.722 |
| `eye-protection` | 786 | 654 |
| `hard-hats` | 339 | 317 |
| `no-helmet_vest` | 205 | 147 |
| `height-safety-monitoring` | 86 | 83 |
| `safety-vests` | 19 | 19 |
| `construction-site-safety` | 2 | 2 |

As prévias visuais salvas mostram, por exemplo, `eye-protection/kp1048` em cor e preto e branco entre treino e validação, além de `eye-protection/kp1029` em frames próximos da mesma câmera. Isso confirma que parte da fila contém a mesma cena ou cenas temporalmente próximas, mesmo sem bytes iguais. Também há pares com poses diferentes, como `hard-hats/000009`: compartilhar nome e dHash baixo não significa ser a mesma fotografia.

A checagem por numeração do nome encontrou **24.338 pares de frames vizinhos em splits diferentes**. Trata-se apenas de proximidade numérica dentro de uma fonte; nomes genéricos podem produzir falsos positivos. A tabela completa permanece no notebook, sem decisão automática de mover arquivos.

## Notebook 06 — classes de origem

O inventário contém **108 entradas dataset:classe**, sendo **98 entradas de fontes independentes quando `combined` é retirado**. Nenhum ID de classe presente nas labels ficou fora do respectivo `data.yaml`. Nomes repetidos como `Hardhat`, `Gloves`, `Person` e classes de ausência aparecem em várias fontes; igualdade de nome não estabelece igualdade da política de anotação. `hard-hats` e `ppe-combined` compartilham imagens e contagens para algumas classes, portanto não se deve somar diretamente essas linhas.

Há **19 entradas com menos de 20 anotações**, concentradas sobretudo em `site-safety-deficiency` e `construction-site-safety`. Exemplos: `shoring` e `bus` com uma anotação cada, `no-plank` com duas. Há mistura de caixas e polígonos em `site-safety-deficiency` e no baseline antigo, o que exigirá uma regra explícita se essas fontes forem aproveitadas.

`CLASSES_ALVO` e `DECISOES` permaneceram vazios: **0 decisões de mapeamento registradas e 98 entradas independentes pendentes**. O notebook ainda não define classes finais nem autoriza mesclar fontes.

## Encaminhamento

1. Definir o escopo e as classes-alvo do próximo modelo, incluindo o tratamento de classes de ausência e de polígonos.
2. Registrar a revisão manual das 44 labels vazias amostradas; ampliar a amostra se houver omissões ou dúvidas sistemáticas.
3. Revisar visualmente pares semelhantes e sequências priorizadas, com atenção às coincidências entre treino e teste e ao baseline `combined`, que duplica fontes antigas.
4. Registrar um mapeamento por fonte e classe, com justificativa e regra para anotações incompletas.
5. Só depois planejar uma nova versão do dataset, agrupar derivados da mesma origem em um único split e repetir a auditoria antes de treinar.

Os dados originais e os resultados anteriores foram preservados.
