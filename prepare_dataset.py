#!/usr/bin/env python
# coding: utf-8

from pathlib import Path
import shutil


BASE_DIR = Path(__file__).resolve().parent
SOURCE_DATASET = BASE_DIR / "dataset" / "helmet_vest"
EXTRA_DATASET = BASE_DIR / "dataset" / "no-helmet_vest"
COMBINED_DATASET = BASE_DIR / "dataset" / "combined"

CLASS_NAMES = [
    "boots",
    "gloves",
    "goggles",
    "helmet",
    "no-boots",
    "no-gloves",
    "no-goggles",
    "no-helmet",
    "no-vest",
    "vest",
]


def copy_original_dataset():
    for split in ("train", "valid", "test"):
        for kind in ("images", "labels"):
            source_dir = SOURCE_DATASET / split / kind
            target_dir = COMBINED_DATASET / split / kind
            target_dir.mkdir(parents=True, exist_ok=True)
            for source_file in source_dir.glob("*"):
                shutil.copy2(source_file, target_dir / source_file.name)


def copy_extra_dataset():
    class_mapping = {0: 7, 1: 8}
    for split in ("train", "valid", "test"):
        source_images = EXTRA_DATASET / split / "images"
        source_labels = EXTRA_DATASET / split / "labels"
        target_images = COMBINED_DATASET / split / "images"
        target_labels = COMBINED_DATASET / split / "labels"

        for source_image in source_images.glob("*"):
            prefixed_name = f"extra_{source_image.name}"
            shutil.copy2(source_image, target_images / prefixed_name)

            source_label = source_labels / f"{source_image.stem}.txt"
            target_label = target_labels / f"extra_{source_image.stem}.txt"
            converted_lines = []
            for line in source_label.read_text(encoding="utf-8").splitlines():
                values = line.split()
                if not values:
                    continue
                values[0] = str(class_mapping[int(values[0])])
                converted_lines.append(" ".join(values))
            target_label.write_text("\n".join(converted_lines) + "\n", encoding="utf-8")


def write_data_yaml():
    yaml_content = "\n".join(
        [
            "train: train/images",
            "val: valid/images",
            "test: test/images",
            "",
            "nc: 10",
            f"names: {CLASS_NAMES}",
            "",
        ]
    )
    (COMBINED_DATASET / "data.yaml").write_text(yaml_content, encoding="utf-8")


def main():
    if COMBINED_DATASET.exists():
        shutil.rmtree(COMBINED_DATASET)
    copy_original_dataset()
    copy_extra_dataset()
    write_data_yaml()
    print(f"Dataset combinado criado em: {COMBINED_DATASET}")


if __name__ == "__main__":
    main()