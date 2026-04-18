import typer
from pathlib import Path

from core.detector import Detector
from core.rules import check_violations
from models.train import train
from utils.logger import log_info, log_warning

app = typer.Typer()

IMAGE_EXTS = {".jpg", ".jpeg", ".png"}
VIDEO_EXTS = {".mp4", ".avi", ".mov"}


@app.command()
def train_model(
    data: str = "data.yaml",
    epochs: int = 100
):
    log_info("Starting training...")
    train(data, epochs)
    log_info("Training finished")


def process_image(detector, path: Path):
    results = detector.detect_image(str(path))
    violations = check_violations(results)

    if violations:
        for v in violations:
            log_warning(f"{path.name}: {v}")


def process_video(detector, path: Path):
    total_violations = 0
    frame_id = 0

    for results, frame in detector.detect_video(str(path)):
        violations = check_violations(results)

        if violations:
            for v in violations:
                log_warning(f"{path.name} | Frame {frame_id}: {v}")
            total_violations += len(violations)

        frame_id += 1

    log_info(f"{path.name}: Total violations = {total_violations}")


def process_path(detector, path: Path):
    if path.suffix.lower() in IMAGE_EXTS:
        process_image(detector, path)

    elif path.suffix.lower() in VIDEO_EXTS:
        process_video(detector, path)


@app.command()
def detect(
    source: str,
    weights: str = "runs/detect/safety_model/weights/best.pt"
):
    detector = Detector(weights)
    source_path = Path(source)

    log_info(f"Processing: {source}")

    if source_path.is_dir():
        files = list(source_path.rglob("*"))

        if not files:
            log_warning("Directory is empty")
            return

        for file in files:
            if file.is_file():
                process_path(detector, file)

    elif source_path.is_file():
        process_path(detector, source_path)

    else:
        log_warning("Invalid path")


if __name__ == "__main__":
    app()