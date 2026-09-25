# Ambiente de desenvolvimento

## Python e aprendizado de máquina

- Python 3.12.2
- PyTorch 2.14.0+cu130, com runtime CUDA 13.0
- Ultralytics 8.4.161

## GPU

- NVIDIA GeForce RTX 3060 Laptop GPU
- 6 GB de VRAM

## Validação do ambiente

O PyTorch detectou CUDA (`torch.cuda.is_available() = True`) e a GPU corretamente. Uma inferência com YOLO26n foi executada no dispositivo CUDA 0.

No teste inicial, o modelo `yolo26n.pt`, com entrada de 640 × 480 pixels, detectou quatro pessoas e um ônibus. O tempo aproximado de inferência foi 8,8 ms. **Esse teste valida apenas o funcionamento do ambiente; não é uma avaliação de desempenho do modelo.**
