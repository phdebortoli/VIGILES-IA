# VIGILES - Deteccao de EPI

Sistema de deteccao de equipamentos de protecao individual (EPI) usando YOLO, OpenCV e webcam.

## Requisitos

- Python 3.11 ou compativel
- Webcam
- Dependencias instaladas com:

```powershell
pip install -r requirements.txt
```

O treinamento atual esta configurado para usar CPU quando nenhuma GPU CUDA estiver disponivel.

## Estrutura principal

- `local_webcam.py`: executa a deteccao em tempo real pela webcam.
- `train_model.py`: treina o modelo forte usando o dataset combinado.
- `prepare_dataset.py`: combina os datasets de EPI e de ausencia de capacete/colete.
- `roboflow_api.py`: executa inferencia usando a API do Roboflow.
- `dataset/combined/`: dataset usado pelo treinamento.
- `models/yolov8n.pt`: modelo base pre-treinado para localizar pessoas.
- `models/safety_model_combined-3/weights/best.pt`: modelo de EPI usado pela webcam.
- `outputs/violations/`: logs e imagens geradas pela deteccao.

## Preparar o dataset

Execute este comando somente quando precisar recriar o dataset combinado:

```powershell
python prepare_dataset.py
```

O script combina os datasets em `dataset/combined/` e gera o arquivo `data.yaml`.

## Treinar a IA

```powershell
python train_model.py
```

O treinamento forte usa:

- Modelo YOLOv8s pre-treinado
- 100 epocas
- Resolucao 640
- Dataset completo
- Early stopping com paciencia de 25 epocas

O resultado esperado fica em:

```text
models/safety_model_strong/weights/best.pt
```

### Usar o modelo treinado

Depois do treinamento, altere `MODEL_PATH` em `local_webcam.py` para:

```python
MODEL_PATH = BASE_DIR / "models" / "safety_model_strong" / "weights" / "best.pt"
```

Isso garante que a webcam use o novo modelo, em vez do modelo anterior.

O modelo atualmente versionado e usado pela webcam esta em:

```text
models/safety_model_combined-3/weights/best.pt
```

## Rodar pela webcam

```powershell
python local_webcam.py
```

Pressione `Esc` para encerrar.

O programa detecta pessoas e classes de EPI, incluindo:

- `helmet`, `vest`, `gloves`, `goggles` e `boots`
- `no-helmet`, `no-vest`, `no-gloves`, `no-goggles` e `no-boots`

## Registros e imagens

O arquivo abaixo recebe registros de eventos com os EPIs presentes e ausentes de cada pessoa:

```text
outputs/violations/violation_log.txt
```

Quando pelo menos uma pessoa esta sem EPI, o sistema salva uma unica foto anotada em `outputs/violations/eventos/`. Essa foto contem todas as pessoas detectadas no momento, com suas caixas, IDs e status. O log referencia a mesma foto para todas as pessoas do evento:

```text
Evento: 20260917_143000 | Foto: eventos/evento_20260917_143000.jpg
ID da pessoa: 1 | Status: EPI completo/parcial detectado | EPI em uso: capacete, colete | EPI ausente: nenhum | Data e horario: 2026-09-17 14:30:00
ID da pessoa: 2 | Status: EPI incompleto | EPI em uso: capacete | EPI ausente: luvas | Data e horario: 2026-09-17 14:30:00
```

O ID acompanha a pessoa enquanto ela permanece visivel durante a execucao usando o rastreador ByteTrack do YOLO. O arquivo de imagem e compartilhado por todas as linhas do mesmo evento, evitando duplicacao.

O intervalo minimo entre registros da mesma pessoa e de 30 segundos. Esse valor pode ser alterado em `local_webcam.py`:

```python
VIOLATION_COOLDOWN_SECONDS = 30
```

Cada evento inclui os EPIs em uso, os EPIs ausentes, a data/hora e a foto de evidencia. O terminal tambem informa quando a imagem foi salva.

## Observacoes

- O modelo precisa estar treinado antes de executar a webcam.
- A webcam principal normalmente usa o indice `0` em `cv2.VideoCapture(0)`.
- O desempenho pode ser menor em CPU, principalmente durante o treinamento com resolucao 640.
