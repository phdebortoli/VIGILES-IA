# VIGILES-IA — Detecção de EPI

Sistema de visão computacional para detecção de Equipamentos de Proteção Individual (EPIs) utilizando YOLO, PyTorch, OpenCV e webcam.

O projeto possui atualmente uma implementação experimental capaz de:

- detectar pessoas;
- detectar EPIs;
- identificar situações de ausência de EPI;
- rastrear pessoas utilizando ByteTrack;
- registrar violações;
- salvar imagens de evidência;
- executar inferência local utilizando GPU NVIDIA quando disponível.

> **Observação:** a implementação atual deve ser considerada um baseline. A arquitetura, o dataset e o processo de treinamento serão evoluídos conforme novos experimentos.

---

## 1. Requisitos

### Software

- Windows
- Python 3.12 ou compatível
- Git
- Webcam para execução em tempo real

### Ambiente validado

O ambiente atual foi validado utilizando:

```text
GPU: NVIDIA GeForce RTX 3060 Laptop GPU
VRAM: 6 GB
Python: 3.12.2
PyTorch: 2.14.0+cu130
CUDA Runtime PyTorch: 13.0
Ultralytics: 8.4.161
```

A GPU não é obrigatória, porém treinamento e inferência serão significativamente mais lentos utilizando apenas CPU.

---

## 2. Clonar o projeto

```powershell
git clone <URL_DO_REPOSITORIO>
cd VIGILES-IA
```

---

## 3. Criar o ambiente virtual

Na raiz do projeto:

```powershell
py -3.12 -m venv .venv
```

Caso o comando `py` não esteja disponível:

```powershell
python -m venv .venv
```

O ambiente virtual mantém as dependências deste projeto separadas das demais instalações Python do computador.

---

## 4. Ativar o ambiente virtual

No PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Quando estiver ativo, o terminal deverá mostrar:

```text
(.venv) PS C:\...\VIGILES-IA>
```

Para conferir qual Python está sendo utilizado:

```powershell
python -c "import sys; print(sys.executable)"
```

O caminho deverá apontar para:

```text
VIGILES-IA\.venv\Scripts\python.exe
```

---

## 5. Desativar o ambiente virtual

Quando terminar de trabalhar no projeto:

```powershell
deactivate
```

O prefixo `(.venv)` desaparecerá do terminal.

Sempre que abrir um novo terminal para trabalhar no projeto, ative novamente:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## 6. Atualizar o pip

Com a `.venv` ativada:

```powershell
python -m pip install --upgrade pip
```

---

## 7. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### PyTorch com GPU NVIDIA

A instalação do PyTorch pode depender da versão CUDA utilizada.

No ambiente atualmente validado, foi utilizada a build CUDA 13.0:

```powershell
python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu130
```

Para verificar se a GPU foi reconhecida:

```powershell
python -c "import torch; print('Torch:', torch.__version__); print('CUDA disponível:', torch.cuda.is_available()); print('CUDA:', torch.version.cuda); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
```

Resultado esperado:

```text
CUDA disponível: True
GPU: NVIDIA GeForce ...
```

Se retornar:

```text
CUDA disponível: False
```

o PyTorch está utilizando CPU.

---

## 8. `.venv` e `.env`

São coisas diferentes.

### `.venv`

É o ambiente virtual Python.

Ativar:

```powershell
.\.venv\Scripts\Activate.ps1
```

Desativar:

```powershell
deactivate
```

### `.env`

É um arquivo utilizado para armazenar configurações locais e segredos, como chaves de API.

Exemplo:

```env
ROBOFLOW_API_KEY=sua_chave_aqui
```

O `.env` nunca deve ser enviado ao Git.

O `.gitignore` deve conter:

```gitignore
.env
.env.*
!.env.example
```

> O `.env` não é ativado como a `.venv`.

Caso a aplicação ainda não carregue `.env` automaticamente, uma variável pode ser configurada temporariamente no PowerShell:

```powershell
$env:ROBOFLOW_API_KEY="SUA_CHAVE_AQUI"
```

Verificar:

```powershell
$env:ROBOFLOW_API_KEY
```

Remover:

```powershell
Remove-Item Env:ROBOFLOW_API_KEY
```

Nunca coloque chaves de API diretamente no código.

---

## 9. Estrutura principal

```text
VIGILES-IA/
├── AGENTS.md
├── CLAUDE.md
├── TERAX.md
├── README.md
├── requirements.txt
├── configs/
│   └── external-datasets.yaml
├── data/
│   └── external/                 # downloads locais, ignorados pelo Git
├── docs/
│   ├── project/
│   ├── architecture/
│   ├── dataset/
│   ├── experiments/
│   ├── decisions/
│   └── features/
├── notebooks/
│   ├── 00_environment_check.ipynb
│   ├── 01_dataset_audit.ipynb
│   ├── 02_dataset_quality_audit.ipynb
│   ├── 03_duplicate_conflict_review.ipynb
│   ├── 04_empty_label_review.ipynb
│   ├── 05_near_duplicate_review.ipynb
│   └── 06_class_mapping_review.ipynb
├── scripts/
│   └── download_external_datasets.py
├── dataset/                     # fontes e conjunto combinado do baseline
├── models/
├── local_webcam.py
├── train_model.py
├── prepare_dataset.py
└── roboflow_api.py
```

### `TERAX.md`

Preserva o contexto histórico e a arquitetura conceitual. As orientações atuais para agentes estão em `AGENTS.md` e `docs/project/agent-protocol.md`.

### `docs/`

Documentação técnica e histórica do projeto. O estado atual fica em `docs/project/current-state.md` e o inventário preliminar em `docs/dataset/dataset-overview.md`.

### `configs/` e `scripts/`

`configs/external-datasets.yaml` lista as fontes e versões dos nove datasets externos. Com `ROBOFLOW_API_KEY` configurada em `.env`, `python scripts/download_external_datasets.py` cria `data/external/` e baixa os conjuntos habilitados. A pasta de downloads é ignorada pelo Git; a configuração e o script são versionados para que o fluxo possa ser reproduzido em outro clone.

### `data/external/`

Contém os nove datasets externos, cada um com `data.yaml` e pastas `train`, `valid` e `test`. Eles ainda não foram combinados com o baseline. Consulte `docs/dataset/dataset-overview.md` para as contagens preliminares.

### `notebooks/`

Notebooks Jupyter utilizados para análise, experimentação e validação. `03_duplicate_conflict_review.ipynb` aprofunda a inspeção de imagens idênticas entre splits, compara labels e exibe exemplos visuais. Sua execução foi analisada em `docs/artifacts/2026-09-25-revisao-conflitos-splits.md`. Os notebooks `04_empty_label_review.ipynb`, `05_near_duplicate_review.ipynb` e `06_class_mapping_review.ipynb` completam a revisão de labels vazias, possíveis versões da mesma imagem e classes de origem. Os três foram executados e salvos em 2026-09-25; os resultados e limites estão em `docs/artifacts/2026-09-25-validacao-complementar-datasets.md`. Eles não alteram os datasets. A próxima etapa é registrar as decisões manuais de revisão e mapeamento antes de qualquer nova versão ou treinamento.

### `local_webcam.py`

Executa a detecção de EPIs em tempo real utilizando webcam.

### `train_model.py`

Executa o treinamento do modelo de detecção de EPIs.

### `prepare_dataset.py`

Combina os datasets utilizados pela implementação baseline.

### `roboflow_api.py`

Executa inferência utilizando a API do Roboflow.

### `dataset/combined/`

Dataset utilizado pelo treinamento baseline atual.

### `models/`

Contém pesos de modelos utilizados pelo projeto.

### `outputs/violations/`

Contém imagens e registros gerados pela detecção de violações.

---

## 10. Jupyter

Com a `.venv` ativada:

```powershell
jupyter lab
```

Caso ainda não esteja instalado:

```powershell
pip install jupyterlab ipykernel
```

Registrar a `.venv` como kernel:

```powershell
python -m ipykernel install --user --name vigiles-ia --display-name "Python (VIGILES-IA)"
```

Nos notebooks, selecione:

```text
Python (VIGILES-IA)
```

Para iniciar a auditoria dos datasets externos, abra `notebooks/01_dataset_audit.ipynb` e execute as células em ordem. O notebook lê a configuração e os datasets, mostra classes, contagens por split, imagens sem label, labels sem imagem e arquivos vazios. O inventário foi executado em 2026-09-25 e os resultados foram registrados em `docs/dataset/dataset-overview.md`. Os notebooks 02 e 03 aprofundaram a verificação de anotações e duplicações; consulte os relatórios em `docs/artifacts/`. Execute-o a partir da raiz do projeto ou de `notebooks/`.

A auditoria de qualidade está em `notebooks/02_dataset_quality_audit.ipynb`. Ela verifica o conteúdo das labels, a distribuição de instâncias por classe, a abertura das imagens e duplicações exatas por SHA-256 nos nove datasets externos e no baseline. Execute as células em ordem com o mesmo kernel e salve o notebook ao terminar. A leitura completa das imagens e o cálculo dos hashes podem levar vários minutos. O notebook não altera os dados originais. Os achados da execução de 2026-09-25 estão em `docs/artifacts/2026-09-25-auditoria-qualidade-datasets.md`; há imagens idênticas em splits diferentes, então não inicie novo treinamento antes da curadoria.

---

## 11. Preparar o dataset baseline

Execute apenas quando precisar recriar o dataset combinado. O script remove e reconstrói `dataset/combined/`, portanto não deve ser usado durante a auditoria dos dados originais:

```powershell
python prepare_dataset.py
```

O script gera:

```text
dataset/combined/
```

e:

```text
dataset/combined/data.yaml
```

O dataset baseline possui atualmente as classes:

```text
boots
gloves
goggles
helmet
no-boots
no-gloves
no-goggles
no-helmet
no-vest
vest
```

> Essa estrutura pertence ao baseline e poderá mudar conforme a evolução do projeto.

---

## 12. Treinar o modelo baseline

Com a `.venv` ativada:

```powershell
python train_model.py
```

O treinamento atual utiliza:

```text
Modelo: YOLOv8s pré-treinado
Épocas: 100
Resolução: 640
Dataset: dataset combinado
Early stopping: patience 25
```

O dispositivo é selecionado automaticamente:

```text
CUDA disponível → GPU
CUDA indisponível → CPU
```

O modelo treinado é salvo em:

```text
models/safety_model_strong/weights/best.pt
```

---

## 13. Selecionar o modelo utilizado pela webcam

O modelo utilizado pela webcam é definido através de `MODEL_PATH` em:

```text
local_webcam.py
```

Para utilizar o modelo mais recente:

```python
MODEL_PATH = BASE_DIR / "models" / "safety_model_strong" / "weights" / "best.pt"
```

---

## 14. Rodar pela webcam

Primeiro ative a `.venv`:

```powershell
.\.venv\Scripts\Activate.ps1
```

Depois:

```powershell
python local_webcam.py
```

Pressione:

```text
Esc
```

para encerrar.

A webcam principal normalmente utiliza:

```python
cv2.VideoCapture(0)
```

Caso existam várias câmeras, o índice poderá precisar ser alterado.

---

## 15. Classes detectadas pelo baseline

### EPIs presentes

```text
helmet
vest
gloves
goggles
boots
```

### Ausência de EPI

```text
no-helmet
no-vest
no-gloves
no-goggles
no-boots
```

O sistema utiliza outro modelo para detectar pessoas.

---

## 16. Tracking

O sistema utiliza ByteTrack para acompanhar pessoas ao longo dos frames.

Exemplo:

```text
Pessoa ID 1
Pessoa ID 2
Pessoa ID 3
```

O ID permite relacionar as detecções de EPI com a pessoa correspondente.

---

## 17. Registros de violações

O log de eventos é armazenado em:

```text
outputs/violations/violation_log.txt
```

As imagens são armazenadas em:

```text
outputs/violations/eventos/
```

Exemplo:

```text
Evento: 20260917_143000 | Foto: eventos/evento_20260917_143000.jpg
ID da pessoa: 1 | Status: EPI completo/parcial detectado | EPI em uso: capacete, colete | EPI ausente: nenhum | Data e horario: 2026-09-17 14:30:00
ID da pessoa: 2 | Status: EPI incompleto | EPI em uso: capacete | EPI ausente: luvas | Data e horario: 2026-09-17 14:30:00
```

Uma mesma imagem pode estar associada a várias pessoas presentes no evento.

---

## 18. Cooldown de eventos

O intervalo atual entre registros é configurado em:

```python
VIOLATION_COOLDOWN_SECONDS = 30
```

em:

```text
local_webcam.py
```

> Essa é a implementação baseline. Futuramente o cooldown poderá ser controlado individualmente por pessoa e por tipo de violação.

---

## 19. Testar o YOLO na GPU

Para fazer um teste rápido:

```powershell
yolo predict model=yolo26n.pt source="https://ultralytics.com/images/bus.jpg" device=0
```

Quando a GPU estiver funcionando corretamente, deverá aparecer algo semelhante a:

```text
CUDA:0 (NVIDIA GeForce RTX 3060 Laptop GPU, 6144MiB)
```

Os resultados temporários ficam em:

```text
runs/detect/predict/
```

A pasta `runs/` deve permanecer no `.gitignore`.

---

## 20. Fluxo para iniciar o projeto

Entre na pasta:

```powershell
cd VIGILES-IA
```

Ative a `.venv`:

```powershell
.\.venv\Scripts\Activate.ps1
```

Atualize o repositório se necessário:

```powershell
git pull
```

### Abrir Jupyter

```powershell
jupyter lab
```

### Executar webcam

```powershell
python local_webcam.py
```

### Preparar dataset

```powershell
python prepare_dataset.py
```

### Treinar modelo

```powershell
python train_model.py
```

### Encerrar o ambiente

```powershell
deactivate
```

---

## 21. Evolução do projeto

A implementação atual será preservada como baseline.

As próximas etapas incluem:

- concluir a revisão visual de labels vazias e possíveis imagens derivadas entre splits;
- definir o mapeamento das classes e a política de anotação;
- criar uma nova versão do dataset com grupos de origem separados entre treino, validação e teste;
- repetir a auditoria na nova versão e registrar sua procedência;
- criação de experimentos reproduzíveis;
- comparação entre diferentes modelos;
- análise de falsos positivos e falsos negativos;
- calibração de thresholds;
- melhoria do tracking;
- análise temporal das detecções;
- separação entre visão computacional e regras de compliance;
- validação em cenários reais.

---

## 22. Documentação

A documentação persistente do projeto fica em:

```text
docs/
```

Experimentos de Machine Learning devem ser documentados em:

```text
docs/experiments/
```

Decisões arquiteturais devem ser registradas em:

```text
docs/decisions/
```

Informações sobre datasets devem ser mantidas em:

```text
docs/dataset/
```

As orientações atuais para agentes de IA ficam em:

```text
AGENTS.md
docs/project/agent-protocol.md
docs/project/current-state.md
```

O `TERAX.md` permanece como registro histórico.

---

## 23. Observações

- Sempre ative a `.venv` antes de executar scripts Python.
- Nunca versione o arquivo `.env`.
- Nunca coloque chaves de API diretamente no código.
- Evite versionar datasets grandes.
- Evite versionar pesos grandes de modelos sem necessidade.
- O desempenho em CPU é significativamente inferior ao uso de GPU.
- Preserve os experimentos anteriores para comparação.
- Não substitua resultados antigos de treinamento.
- Atualize a documentação conforme o projeto evoluir.