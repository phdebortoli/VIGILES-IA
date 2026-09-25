# Revisão de conflitos entre splits — 2026-09-25

## Escopo

Resultados salvos do `notebooks/03_duplicate_conflict_review.ipynb`, executado nas 148.324 posições de imagem dos nove datasets externos e três diretórios do baseline. As seis células de código terminaram sem erro; não houve alteração nos dados.

## Achados

O notebook confirmou 98.786 hashes SHA-256 distintos e zero erros de leitura. A análise por dataset encontrou **1.502 grupos** de imagens com bytes idênticos em mais de um split. Esse número conta `helmet_vest` e sua cópia derivada `combined` separadamente; descontada essa repetição, há **1.472 grupos de hashes únicos** já registrados na auditoria anterior.

| Dataset | Classes divergentes | Mesmas classes, geometria/texto divergente | Labels iguais | Total |
|---|---:|---:|---:|---:|
| `ppe-combined` | 1.408 | 0 | 32 | 1.440 |
| `helmet_vest` | 21 | 8 | 1 | 30 |
| `combined` (derivado) | 21 | 8 | 1 | 30 |
| `safety-harness` | 2 | 0 | 0 | 2 |

Há **570 registros por dataset envolvendo o split de teste**. Esse número inclui os grupos copiados no `combined` e não deve ser interpretado como 570 imagens únicas. A distinção `classes divergentes` significa que os conjuntos de IDs presentes nos arquivos de label são diferentes; não prova qual arquivo está correto. A comparação ignora a ordem das linhas e espaços extras.

A amostra visual salva mostra `frame1317` e frames vizinhos repetidos entre treino e validação/teste de `ppe-combined`. Uma versão anota óculos de proteção no trabalhador à esquerda; a outra anota ausência de luvas no braço de uma pessoa à direita. As marcações não são necessariamente mutuamente exclusivas, mas cada label isolada pode estar incompleta para uma tarefa multiclasse. É necessária revisão da política de anotação e dos objetos visíveis antes de escolher, combinar ou descartar labels.

As coincidências entre datasets externos repetem a auditoria anterior: `hard-hats`/`ppe-combined` compartilham 19.742 hashes (1.319 em splits diferentes), `eye-protection`/`ppe-combined` 6.283 (122) e `ppe-combined`/`safety-gloves` 3.373 (123). Os pares se sobrepõem; suas contagens não devem ser somadas.

## Pistas de derivados

O notebook identificou **8.068 grupos** com o mesmo nome anterior ao sufixo do Roboflow em splits diferentes, mas bytes distintos. Destaques: 2.205 em `height-safety-monitoring`, 2.029 em `ppe-combined`, 654 em `eye-protection` e 465 em `hard-hats`. O baseline `combined` repete 1.255 grupos das fontes antigas. A igualdade de nome é apenas uma pista: pode indicar versões aumentadas da mesma imagem ou uma colisão de nomes genéricos. A confirmação exige comparação visual/perceptual e análise da origem.

## Decisão de trabalho

Os splits atuais não servem como base para uma avaliação independente após uma combinação direta. Nenhuma classe, label, imagem ou divisão deve ser alterada automaticamente. Próximas verificações: executar os notebooks 04 (labels vazias), 05 (semelhança e frames vizinhos) e 06 (inventário/mapeamento de classes); registrar as decisões de curadoria e só então criar uma versão nova e auditável do dataset.
