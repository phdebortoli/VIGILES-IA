import os
from pathlib import Path

import yaml
from dotenv import load_dotenv
from roboflow import Roboflow


# =========================================================
# Caminhos do projeto
# =========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

CONFIG_FILE = PROJECT_ROOT / "configs" / "external-datasets.yaml"
ENV_FILE = PROJECT_ROOT / ".env"
OUTPUT_ROOT = PROJECT_ROOT / "data" / "external"


# =========================================================
# Carregar configurações
# =========================================================

load_dotenv(ENV_FILE)

api_key = os.getenv("ROBOFLOW_API_KEY")

if not api_key:
    raise RuntimeError(
        "ROBOFLOW_API_KEY não encontrada no arquivo .env"
    )

if not CONFIG_FILE.exists():
    raise FileNotFoundError(
        f"Arquivo de configuração não encontrado: {CONFIG_FILE}"
    )

with open(CONFIG_FILE, "r", encoding="utf-8") as file:
    config = yaml.safe_load(file)

datasets = config.get("datasets", [])

if not datasets:
    raise RuntimeError(
        "Nenhum dataset encontrado em external-datasets.yaml"
    )


# =========================================================
# Roboflow
# =========================================================

rf = Roboflow(api_key=api_key)

OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)


# =========================================================
# Download
# =========================================================

enabled_datasets = [
    dataset
    for dataset in datasets
    if dataset.get("enabled", True)
]

print()
print("=" * 60)
print("VIGILES-IA - Download de datasets externos")
print("=" * 60)
print(f"Datasets habilitados: {len(enabled_datasets)}")
print()


for index, dataset_info in enumerate(enabled_datasets, start=1):

    dataset_id = dataset_info["id"]
    workspace = dataset_info["workspace"]
    project_name = dataset_info["project"]
    version_number = dataset_info["version"]
    dataset_format = dataset_info.get("format", "yolov8")

    destination = OUTPUT_ROOT / dataset_id

    print(
        f"[{index}/{len(enabled_datasets)}] "
        f"{dataset_info.get('name', dataset_id)}"
    )

    print(f"  Workspace: {workspace}")
    print(f"  Projeto:   {project_name}")
    print(f"  Versão:    {version_number}")
    print(f"  Formato:   {dataset_format}")
    print(f"  Destino:   {destination}")

    # Evita baixar novamente um dataset já existente
    if (destination / "data.yaml").exists():
        print("  -> Dataset já existe. Pulando.")
        print()
        continue

    try:
        project = rf.workspace(workspace).project(project_name)

        version = project.version(version_number)

        version.download(
            dataset_format,
            location=str(destination),
            overwrite=True,
        )

        print("  -> Download concluído.")

    except Exception as error:
        print("  -> ERRO ao baixar dataset:")
        print(f"     {error}")

    print()


print("=" * 60)
print("Downloads finalizados.")
print(f"Pasta: {OUTPUT_ROOT}")
print("=" * 60)