"""Entry point for the static sign language translator."""

import sys

import cv2

from src.input.camera_service import CameraService
from src.output.display_service import DisplayService
from src.output.result_formatter import ResultFormatter
from src.pipeline.translator_pipeline import TranslatorPipeline
from src.preprocessing.hand_detector import HandDetector
from src.preprocessing.image_processor import ImageProcessor
from src.recognition.model_builder import ModelBuilder
from src.recognition.predictor import Predictor
from src.utils.config_loader import ConfigLoader


def initialize_services(config_path: str) -> tuple:
    """Load config, wire all services, and return (camera, pipeline, display) for the runtime loop."""
    loader = ConfigLoader(config_path)
    config = loader.load()

    model_cfg = config.get("model") or {}
    app_cfg = config.get("app") or {}
    camera_index = int(app_cfg.get("camera_index", 0))
    resolution = tuple(app_cfg.get("resolution", [640, 480]))
    label_map_path = str(app_cfg.get("labels_path", "data/labels.json"))
    window_name = str(app_cfg.get("window_name", "Sign Language Translator"))

    camera = CameraService(camera_index, resolution)
    detector = HandDetector(config)
    processor = ImageProcessor(config)
    builder = ModelBuilder(config)
    model = builder.build_model()
    model = builder.compile_model(model)
    weights_path = model_cfg.get("weights_path", "")
    if weights_path:
        model = builder.load_weights(model, weights_path)
    predictor = Predictor(model, config)
    formatter = ResultFormatter(label_map_path)
    formatter.load_labels()
    pipeline = TranslatorPipeline(detector, processor, predictor, formatter)
    display = DisplayService(window_name)

    return (camera, pipeline, display)


def main() -> None:
    """Parse config path, run camera loop with pipeline and display, exit on ESC."""
    config_path = sys.argv[1] if len(sys.argv) > 1 else "configs/scratch_config.yaml"
    camera, pipeline, display = initialize_services(config_path)

    camera.start()
    try:
        while camera.is_open():
            frame = camera.read_frame()
            if frame is None:
                continue
            prediction_text = pipeline.process_frame(frame)
            display.render(frame, prediction_text)
            if cv2.waitKey(1) & 0xFF == 27:
                break
    finally:
        pipeline.shutdown()
        display.close()
        camera.release()


if __name__ == "__main__":
    main()
