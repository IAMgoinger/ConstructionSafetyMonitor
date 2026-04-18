from ultralytics import YOLO


def train(data_yaml: str, epochs: int = 50):
    model = YOLO("yolov8s.pt")

    model.train(
        data=data_yaml,
        epochs=50,
        imgsz=640,
        batch=16,
        lr0=0.005,
        cos_lr=True,
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=10,
        translate=0.1,
        scale=0.5,
        fliplr=0.5,
        dropout=0.1,
        name="safety_model",
        device='cuda:0',
        workers = 4,
        amp = True,
        patience = 10,
    )