# Protocolo de Trabalho para Agentes de IA

## Objetivo

Este documento define como agentes de IA devem trabalhar dentro do projeto VIGILES-IA.

O objetivo é manter o projeto:

- organizado;
- documentado;
- reproduzível;
- rastreável;
- compreensível por diferentes agentes;
- independente do histórico de uma conversa específica.

A documentação faz parte da implementação e deve ser tratada como parte integrante do projeto.

---

## Idioma do projeto

Toda a documentação do projeto deve ser escrita em português do Brasil.

Isso inclui:

- artefatos;
- decisões arquiteturais;
- documentação de dataset;
- documentação de experimentos;
- estado atual do projeto;
- documentação de funcionalidades;
- relatórios;
- resumos técnicos.

Nomes técnicos podem permanecer em inglês quando fizer sentido.

Exemplos:

- nomes de bibliotecas;
- APIs;
- classes;
- funções;
- endpoints;
- comandos;
- nomes de arquivos;
- nomes de modelos;
- métricas;
- termos consolidados da área.

O código-fonte não precisa ser traduzido para português.

---

## Antes de iniciar um trabalho relevante

Antes de realizar qualquer alteração significativa:

1. Ler `docs/project/current-state.md`.
2. Ler a documentação relacionada à área que será modificada.
3. Inspecionar os arquivos reais envolvidos.
4. Verificar o estado atual do código antes de fazer afirmações.
5. Não depender exclusivamente de conversas anteriores.
6. Não assumir informações que possam ser verificadas diretamente no repositório.

Quando houver divergência entre documentação e implementação:

- verificar o código;
- identificar a inconsistência;
- corrigir a documentação quando apropriado;
- não inventar qual versão está correta sem evidência.

---

## Fonte de verdade

A implementação real presente no repositório é a fonte de verdade para detalhes de código.

A documentação representa:

- contexto;
- decisões;
- histórico;
- intenção;
- estado conhecido;
- resultados de experimentos.

O agente deve utilizar ambos.

Nunca fazer afirmações sobre arquivos, funções, datasets, métricas ou comportamento do sistema sem antes verificar quando essa informação estiver disponível no projeto.

---

## Protocolo de documentação

Após realizar trabalho significativo:

1. Atualizar a documentação relacionada.
2. Atualizar `docs/project/current-state.md` quando o estado do projeto tiver mudado.
3. Criar um artefato em `docs/artifacts/` quando apropriado.
4. Registrar decisões arquiteturais em `docs/decisions/`.
5. Registrar experimentos de Machine Learning em `docs/experiments/`.
6. Atualizar documentação do dataset quando houver mudanças nos dados.
7. Atualizar o `README.md` quando instalação, configuração ou execução forem alteradas.
8. Utilizar links do Foam quando houver relação clara entre documentos.

Nunca deixar conhecimento importante apenas na conversa com a IA.

---

## Trabalho significativo

Considera-se trabalho significativo:

- implementação de nova funcionalidade;
- alteração de comportamento existente;
- correção de bug relevante;
- mudança arquitetural;
- alteração de integração;
- mudança na estrutura de dataset;
- criação de nova versão de dataset;
- alteração de classes de Machine Learning;
- mudança de configuração de treinamento;
- execução de experimento relevante;
- criação de pipeline;
- alteração importante no processo de execução;
- mudança de estratégia de inferência;
- decisão que afete trabalhos futuros.

Mudanças pequenas não precisam gerar artefato.

Exemplos de mudanças pequenas:

- correção de typo;
- ajustes de formatação;
- comentários simples;
- renomeações sem impacto de comportamento;
- pequenas melhorias de legibilidade.

---

## Artefatos

Trabalhos significativos devem criar um artefato quando houver valor em registrar a implementação realizada.

Os artefatos devem ser armazenados em:

`docs/artifacts/`

Formato recomendado para nome:

`AAAA-MM-DD-descricao-curta.md`

Exemplo:

`2026-09-24-auditoria-dataset.md`

Cada artefato deve conter, quando aplicável:

- título;
- data;
- objetivo;
- contexto;
- resumo do que foi realizado;
- arquivos criados;
- arquivos modificados;
- comportamento alterado;
- decisões tomadas;
- problemas encontrados;
- validações realizadas;
- testes executados;
- documentação relacionada;
- limitações conhecidas;
- trabalho restante.

---

## Experimentos de Machine Learning

Todo experimento relevante de Machine Learning deve ser documentado em:

`docs/experiments/`

Cada experimento deve possuir um identificador único.

Exemplo:

`EXP-001`

A documentação deve registrar, quando aplicável:

- identificador;
- data;
- objetivo;
- hipótese;
- versão do dataset;
- modelo;
- pesos iniciais;
- parâmetros de treinamento;
- número de épocas;
- resolução;
- batch size;
- optimizer;
- learning rate;
- augmentations;
- hardware utilizado;
- tempo de treinamento;
- Precision;
- Recall;
- F1;
- mAP50;
- mAP50-95;
- métricas por classe;
- matriz de confusão;
- problemas encontrados;
- observações;
- conclusão;
- próximos passos.

Resultados antigos nunca devem ser sobrescritos.

Caso um experimento seja repetido com mudanças relevantes, criar um novo experimento.

---

## Regras para datasets

Mudanças em datasets devem ser documentadas.

Datasets devem possuir versões conceituais.

Exemplo:

- `dataset-v1`
- `dataset-v2`
- `dataset-v3`

Sempre registrar:

- origem dos dados;
- classes;
- quantidade de imagens;
- quantidade de instâncias;
- critérios de divisão;
- transformações realizadas;
- problemas conhecidos;
- alterações em relação à versão anterior.

O agente não deve, sem aprovação explícita:

- excluir arquivos do dataset;
- modificar os splits de treino, validação ou teste;
- alterar classes;
- alterar mapeamento de classes;
- substituir o dataset original.

O conjunto de teste não deve ser utilizado para:

- treinamento;
- ajuste de hiperparâmetros;
- seleção de modelo.

Deve ser considerada a possibilidade de vazamento de dados, principalmente quando imagens são extraídas de vídeos.

Frames muito próximos do mesmo vídeo não devem ser distribuídos aleatoriamente entre treino, validação e teste sem análise.

---

## Decisões arquiteturais

Decisões arquiteturais importantes devem ser registradas em:

`docs/decisions/`

Uma decisão deve ser criada quando houver uma escolha relevante que afete:

- arquitetura;
- estrutura do sistema;
- estratégia de detecção;
- estratégia de tracking;
- regras de compliance;
- armazenamento;
- integração;
- infraestrutura;
- escolha de tecnologia;
- estratégia de Machine Learning.

Decisões antigas não devem ser apagadas.

Caso uma decisão anterior seja substituída:

1. criar uma nova decisão;
2. referenciar a decisão anterior;
3. indicar que a anterior foi substituída.

---

## Uso do Foam

A documentação do projeto utiliza Markdown e pode ser navegada através do Foam.

Quando houver relação entre documentos, utilizar `[[wikilinks]]`.

Exemplos:

`[[current-state]]`

`[[dataset-overview]]`

`[[architecture]]`

`[[exp-001-yolo-baseline]]`

Os links devem ser utilizados quando ajudarem a criar relações úteis entre:

- funcionalidades;
- decisões;
- datasets;
- experimentos;
- arquitetura;
- artefatos.

Evitar criar links desnecessários apenas para aumentar o grafo.

---

## Regras contra suposições

O agente deve evitar suposições desnecessárias.

Nunca inventar:

- arquivos;
- funções;
- classes;
- endpoints;
- métricas;
- resultados;
- estrutura de dataset;
- configurações;
- decisões arquiteturais;
- comportamentos do sistema.

Quando uma informação puder ser verificada no projeto:

1. verificar;
2. utilizar a informação encontrada.

Quando não for possível determinar:

1. informar que não foi possível confirmar;
2. não fabricar uma resposta;
3. registrar a incerteza quando relevante.

---

## Limites de alteração

Não realizar sem aprovação explícita:

- exclusão de datasets;
- exclusão de modelos baseline;
- exclusão de documentação histórica;
- reescrita de histórico Git;
- `force push`;
- alteração de classes de Machine Learning;
- alteração dos splits do dataset;
- grandes mudanças arquiteturais fora do escopo solicitado;
- substituição de resultados antigos;
- remoção de experimentos anteriores.

---

## Git

O histórico Git faz parte da rastreabilidade do projeto.

Evitar incluir:

- `.venv`;
- caches;
- arquivos temporários;
- credenciais;
- `.env`;
- secrets;
- datasets grandes;
- outputs gerados;
- pesos grandes sem decisão explícita.

Commits devem possuir mensagens claras e relacionadas à alteração realizada.

Não reescrever histórico Git sem solicitação explícita.

---

## Validação

Antes de considerar um trabalho significativo concluído:

1. executar testes relevantes quando existirem;
2. executar o código alterado quando for viável;
3. verificar erros de sintaxe;
4. verificar imports;
5. validar os resultados relevantes;
6. registrar o que foi testado;
7. informar claramente o que não foi validado.

Não afirmar que algo funciona se não tiver sido executado ou validado.

---

## Atualização do estado atual

`docs/project/current-state.md` deve permanecer curto e representar apenas o estado atual.

Ele não deve virar um histórico completo do projeto.

Atualizar quando houver mudança em:

- fase atual;
- objetivo atual;
- ambiente;
- baseline;
- problemas conhecidos;
- próxima tarefa;
- restrições atuais.

O histórico detalhado deve permanecer em:

- artefatos;
- decisões;
- experimentos;
- documentação específica.

---

## Conclusão de uma tarefa

Ao terminar um trabalho significativo, o agente deve informar:

- o que foi alterado;
- quais arquivos foram criados;
- quais arquivos foram modificados;
- quais testes foram executados;
- o que foi validado;
- qual documentação foi atualizada;
- se algum artefato foi criado;
- quais problemas permanecem;
- qual é o próximo passo sugerido, quando aplicável.

O projeto deve permanecer compreensível para outro agente sem depender da conversa anterior.

---

## Princípio principal

O conhecimento importante deve viver no projeto.

Conversas são temporárias.

Código, documentação, decisões, experimentos, artefatos e histórico Git são persistentes.