#!/usr/bin/env python
# coding: utf-8

from pathlib import Path

import cv2
from ultralytics import YOLO
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent
#modelo inicial
#MODEL_PATH = BASE_DIR / "models" / "safety_model_combined-3" / "weights" / "best.pt"

#Modelo treinado mais recente
MODEL_PATH = BASE_DIR / "models" / "safety_model_combined" / "weights" / "best.pt"
PERSON_MODEL_PATH = BASE_DIR / "models" / "yolov8n.pt"
# Valores menores mantem a webcam responsiva em computadores sem GPU.
INFERENCE_SIZE = 224
FRAME_SKIP = 10
CONFIDENCE_THRESHOLD = 0.65
CLASS_CONFIDENCE_THRESHOLDS = {
    "helmet": 0.80,
}
# Intervalo minimo entre registros da mesma pessoa.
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
EVENTS_DIR = OUTPUT_DIR / "eventos"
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
    EVENTS_DIR.mkdir(parents=True, exist_ok=True)
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        raise RuntimeError("Nao foi possivel abrir a webcam.")

    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    last_result = None
    last_person_result = None
    frame_number = 0
    last_event_logged = None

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
                last_person_result = person_model.track(
                    frame,
                    imgsz=INFERENCE_SIZE,
                    conf=CONFIDENCE_THRESHOLD,
                    classes=[0],
                    persist=True,
                    tracker="bytetrack.yaml",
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

            tracked_persons = []
            if last_person_result is not None and last_person_result.boxes is not None:
                for box in last_person_result.boxes:
                    person_box = tuple(map(int, box.xyxy[0].tolist()))
                    person_boxes.append(person_box)
                    if box.id is None:
                        continue
                    track_id = int(box.id[0])
                    tracked_persons.append((track_id, person_box))

            person_states = {}
            for track_id, person_box in tracked_persons:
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

                person_states[track_id] = (person_violations, person_present)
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
            has_violation = any(
                person_violations for person_violations, _ in person_states.values()
            )
            if has_violation and (
                last_event_logged is None
                or (now - last_event_logged).total_seconds() >= VIOLATION_COOLDOWN_SECONDS
            ):
                timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
                file_timestamp = now.strftime("%Y%m%d_%H%M%S")
                event_image_path = EVENTS_DIR / f"evento_{file_timestamp}.jpg"
                event_image_name = event_image_path.relative_to(OUTPUT_DIR).as_posix()
                cv2.imwrite(str(event_image_path), frame)

                log_lines = [
                    f"Evento: {file_timestamp} | Foto: {event_image_name}\n"
                ]
                for track_id, (person_violations, person_present) in person_states.items():
                    present_items = [PRESENT_LABELS[label] for label in sorted(person_present)]
                    missing_items = [VIOLATION_CLASSES[label] for label in sorted(person_violations)]
                    present_text = ", ".join(present_items) if present_items else "nenhum"
                    missing_text = ", ".join(missing_items) if missing_items else "nenhum"
                    if person_violations:
                        status_text = "EPI incompleto"
                    elif person_present:
                        status_text = "EPI completo/parcial detectado"
                    else:
                        status_text = "sem EPI confirmado"
                    log_lines.append(
                        f"ID da pessoa: {track_id} | Status: {status_text} | "
                        f"EPI em uso: {present_text} | EPI ausente: {missing_text} | "
                        f"Data e horario: {timestamp}\n"
                    )

                with VIOLATION_LOG.open("a", encoding="utf-8") as log:
                    log.writelines(log_lines)
                    log.write("\n")

                print(f"Evento registrado: foto salva em {event_image_path}")
                last_event_logged = now

            cv2.imshow("PPE - modelo local", frame)
            frame_number += 1
            if cv2.waitKey(1) & 0xFF == 27:
                break
    except KeyboardInterrupt:
        print("Execucao interrompida pelo usuario.")
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
