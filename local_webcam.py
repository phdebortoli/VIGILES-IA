#!/usr/bin/env python
# coding: utf-8

from pathlib import Path

import cv2
from ultralytics import YOLO
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "safety_model_combined-3" / "weights" / "best.pt"
PERSON_MODEL_PATH = BASE_DIR / "models" / "yolov8n.pt"
INFERENCE_SIZE = 320
FRAME_SKIP = 3
CONFIDENCE_THRESHOLD = 0.65
CLASS_CONFIDENCE_THRESHOLDS = {
    "helmet": 0.80,
}
# Intervalo minimo entre registros do mesmo tipo de EPI.
VIOLATION_COOLDOWN_SECONDS = 30
VIOLATION_CLASSES = {
    "no-helmet": "capacete",
    "no-vest": "colete",
    "no-gloves": "luvas",
    "no-goggles": "oculos",
    "no-boots": "botas",
}
PRESENT_CLASSES = {"helmet", "vest", "gloves", "goggles", "boots"}
PRESENT_LABELS = {
    "helmet": "capacete",
    "vest": "colete",
    "gloves": "luvas",
    "goggles": "oculos",
    "boots": "botas",
}
OUTPUT_DIR = BASE_DIR / "outputs" / "violations"
MISSING_EPI_DIR = OUTPUT_DIR / "sem_epi"
PRESENT_EPI_DIR = OUTPUT_DIR / "com_epi"
VIOLATION_LOG = OUTPUT_DIR / "violation_log.txt"


def center_inside(box, person_box):
    x1, y1, x2, y2 = box
    px1, py1, px2, py2 = person_box
    center_x = (x1 + x2) / 2
    center_y = (y1 + y2) / 2
    return px1 <= center_x <= px2 and py1 <= center_y <= py2


def main():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(f"Modelo nao encontrado: {MODEL_PATH}")
    if not PERSON_MODEL_PATH.is_file():
        raise FileNotFoundError(f"Modelo de pessoas nao encontrado: {PERSON_MODEL_PATH}")

    ppe_model = YOLO(str(MODEL_PATH))
    person_model = YOLO(str(PERSON_MODEL_PATH))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    MISSING_EPI_DIR.mkdir(parents=True, exist_ok=True)
    PRESENT_EPI_DIR.mkdir(parents=True, exist_ok=True)
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Nao foi possivel abrir a webcam.")

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    last_result = None
    last_person_result = None
    frame_number = 0
    last_logged = {}
    last_present_logged = {}

    try:
        while True:
            success, frame = camera.read()
            if not success:
                print("Nao foi possivel ler um frame da webcam.")
                break

            if frame_number % FRAME_SKIP == 0:
                last_result = ppe_model.predict(
                    frame,
                    imgsz=INFERENCE_SIZE,
                    conf=CONFIDENCE_THRESHOLD,
                    verbose=False,
                )[0]
                last_person_result = person_model.predict(
                    frame,
                    imgsz=INFERENCE_SIZE,
                    conf=CONFIDENCE_THRESHOLD,
                    classes=[0],
                    verbose=False,
                )[0]

            ppe_detections = []
            person_boxes = []

            if last_result is not None and last_result.boxes is not None:
                for box in last_result.boxes:
                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    confidence = float(box.conf[0])
                    class_id = int(box.cls[0])
                    label = ppe_model.names[class_id]
                    if confidence < CLASS_CONFIDENCE_THRESHOLDS.get(label, CONFIDENCE_THRESHOLD):
                        continue
                    ppe_detections.append(([x1, y1, x2, y2], label, confidence))

            if last_person_result is not None and last_person_result.boxes is not None:
                for box in last_person_result.boxes:
                    person_boxes.append(tuple(map(int, box.xyxy[0].tolist())))

            detected_violations = set()
            detected_present = set()
            for person_box in person_boxes:
                person_violations = set()
                person_present = set()
                for object_box, label, confidence in ppe_detections:
                    if not center_inside(object_box, person_box):
                        continue

                    x1, y1, x2, y2 = object_box

                    if label in VIOLATION_CLASSES:
                        person_violations.add(label)
                    elif label in PRESENT_CLASSES:
                        person_present.add(label)

                    detection_color = (0, 0, 255) if label in VIOLATION_CLASSES else (0, 220, 0)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), detection_color, 2)
                    cv2.putText(
                        frame,
                        f"{label} {confidence:.2f}",
                        (x1, max(20, y1 - 8)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.55,
                        detection_color,
                        2,
                    )

                detected_violations.update(person_violations)
                detected_present.update(person_present)
                px1, py1, px2, py2 = person_box
                person_color = (0, 0, 255) if person_violations else (0, 220, 0)
                person_status = (
                    "Falta: " + ", ".join(VIOLATION_CLASSES[label] for label in sorted(person_violations))
                    if person_violations
                    else "EPI detectado" if person_present else "Sem EPI confirmado"
                )
                cv2.rectangle(frame, (px1, py1), (px2, py2), person_color, 2)
                cv2.putText(
                    frame,
                    person_status,
                    (px1, max(20, py1 - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.55,
                    person_color,
                    2,
                )

            for object_box, label, confidence in ppe_detections:
                if any(center_inside(object_box, person_box) for person_box in person_boxes):
                    continue
                x1, y1, x2, y2 = object_box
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

            now = datetime.now()
            for label in detected_violations:
                last_time = last_logged.get(label)
                if last_time and (now - last_time).total_seconds() < VIOLATION_COOLDOWN_SECONDS:
                    continue

                timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
                file_timestamp = now.strftime("%Y%m%d_%H%M%S")
                item = VIOLATION_CLASSES[label]
                image_path = MISSING_EPI_DIR / f"PPE_{label}_{file_timestamp}.jpg"
                log_text = f"Item ausente: {item} | Data e horario: {timestamp}\n"

                cv2.imwrite(str(image_path), frame)
                with VIOLATION_LOG.open("a", encoding="utf-8") as log:
                    log.write(log_text)

                print(f"Violacao registrada: {log_text.strip()}")
                print(f"Imagem salva em: {image_path}")
                last_logged[label] = now

            for label in detected_present:
                last_time = last_present_logged.get(label)
                if last_time and (now - last_time).total_seconds() < VIOLATION_COOLDOWN_SECONDS:
                    continue

                timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
                file_timestamp = now.strftime("%Y%m%d_%H%M%S")
                item = PRESENT_LABELS[label]
                image_path = PRESENT_EPI_DIR / f"PPE_present_{label}_{file_timestamp}.jpg"
                log_text = f"EPI em uso: {item} | Data e horario: {timestamp}\n"

                cv2.imwrite(str(image_path), frame)
                with VIOLATION_LOG.open("a", encoding="utf-8") as log:
                    log.write(log_text)

                print(f"EPI em uso registrado: {log_text.strip()}")
                print(f"Imagem salva em: {image_path}")
                last_present_logged[label] = now

            cv2.imshow("PPE - modelo local", frame)
            frame_number += 1
            if cv2.waitKey(1) & 0xFF == 27:
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
