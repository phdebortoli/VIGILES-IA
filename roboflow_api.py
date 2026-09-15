#!/usr/bin/env python
# coding: utf-8

import argparse
import os
import tempfile
from pathlib import Path

import cv2
from inference_sdk import InferenceHTTPClient

MODEL_ID = "ppe-detection-qlq3d/1"
API_URL = "https://serverless.roboflow.com"


def create_client() -> InferenceHTTPClient:
    api_key = os.getenv("ROBOFLOW_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ROBOFLOW_API_KEY nao foi configurada. "
            "Configure-a no PowerShell antes de executar."
        )

    return InferenceHTTPClient(api_url=API_URL, api_key=api_key)


def infer_image(client: InferenceHTTPClient, image_path: str) -> dict:
    path = Path(image_path)
    if not path.is_file():
        raise FileNotFoundError(f"Imagem nao encontrada: {path}")

    return client.infer(str(path), model_id=MODEL_ID)


def predictions_from_result(result: dict) -> list[dict]:
    if isinstance(result, list):
        return result
    return result.get("predictions", [])


def draw_predictions(frame, result: dict):
    predictions = predictions_from_result(result)

    for prediction in predictions:
        label = prediction.get("class", "unknown")
        confidence = float(prediction.get("confidence", 0))
        center_x = float(prediction.get("x", 0))
        center_y = float(prediction.get("y", 0))
        width = float(prediction.get("width", 0))
        height = float(prediction.get("height", 0))

        x1 = max(0, int(center_x - width / 2))
        y1 = max(0, int(center_y - height / 2))
        x2 = min(frame.shape[1] - 1, int(center_x + width / 2))
        y2 = min(frame.shape[0] - 1, int(center_y + height / 2))

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 220, 0), 2)
        cv2.putText(
            frame,
            f"{label} {confidence:.2f}",
            (x1, max(20, y1 - 8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 220, 0),
            2,
        )

    cv2.putText(
        frame,
        f"Deteccoes: {len(predictions)}",
        (10, 28),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 220, 0),
        2,
    )
    return frame


def temporary_jpeg(frame) -> str:
    success, encoded = cv2.imencode(".jpg", frame)
    if not success:
        raise RuntimeError("Nao foi possivel codificar o frame como JPEG")

    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as temporary_file:
        temporary_file.write(encoded.tobytes())
        return temporary_file.name


def run_image(client: InferenceHTTPClient, image_path: str, output_path: str | None):
    frame = cv2.imread(image_path)
    if frame is None:
        raise RuntimeError(f"Nao foi possivel abrir a imagem: {image_path}")

    result = infer_image(client, image_path)
    annotated = draw_predictions(frame, result)
    print(result)

    if output_path:
        cv2.imwrite(output_path, annotated)
        print(f"Resultado salvo em: {output_path}")
    else:
        cv2.imshow("Roboflow - PPE", annotated)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


def run_capture(client: InferenceHTTPClient, source, every: int):
    capture = cv2.VideoCapture(source)
    if not capture.isOpened():
        raise FileNotFoundError(f"Camera ou fonte nao encontrada: {source}")

    last_result = {"predictions": []}
    frame_number = 0

    try:
        while True:
            success, frame = capture.read()
            if not success:
                break

            if frame_number % every == 0:
                temporary_path = temporary_jpeg(frame)
                try:
                    last_result = infer_image(client, temporary_path)
                finally:
                    Path(temporary_path).unlink(missing_ok=True)

            annotated = draw_predictions(frame, last_result)
            cv2.imshow("Roboflow - PPE", annotated)
            frame_number += 1

            if cv2.waitKey(1) & 0xFF == 27:
                break
    finally:
        capture.release()
        cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description="Deteccao de EPI usando modelo hospedado no Roboflow")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--image", help="Caminho de uma imagem para testar")
    source.add_argument("--video", help="Caminho do video para analisar")
    source.add_argument(
        "--camera",
        type=int,
        help="Indice da camera (normalmente 0 para a webcam principal)",
    )
    parser.add_argument("--output", help="Salva a imagem anotada neste caminho")
    parser.add_argument(
        "--every",
        type=int,
        default=5,
        help="Envia um a cada N frames no modo video (padrao: 5)",
    )
    args = parser.parse_args()

    if args.every < 1:
        parser.error("--every precisa ser maior ou igual a 1")

    client = create_client()
    if args.image:
        run_image(client, args.image, args.output)
    elif args.camera is not None:
        run_capture(client, args.camera, args.every)
    else:
        run_capture(client, args.video, args.every)


if __name__ == "__main__":
    main()
