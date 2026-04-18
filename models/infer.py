from ultralytics import YOLO


def run_inference(weights: str, source: str):
    model = YOLO(weights)
    results = model(source, save=True)

    return results