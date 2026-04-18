from ultralytics import YOLO
import cv2


class Detector:
    def __init__(self, weights: str):
        self.model = YOLO(weights)

    def detect_image(self, path: str):
        results = self.model(path)
        return results

    def detect_video(self, path: str):
        cap = cv2.VideoCapture(path)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            results = self.model(frame)

            yield results, frame

        cap.release()