import numpy as np
from pathlib import Path
from app.config import settings


class ModelManager:
    """Manages TFLite model lifecycle. Loaded once at app startup."""

    def __init__(self, model_path: Path):
        self.model_path = model_path
        self.interpreter = None
        self.input_details = None
        self.output_details = None
        self._loaded = False
        self._is_imagenet = False

    def load(self):
        if settings.USE_MOCK_MODEL:
            from app.cv.mock_model import MockInterpreter
            self.interpreter = MockInterpreter()
            self._loaded = True
            return

        try:
            from tflite_runtime.interpreter import Interpreter
        except ImportError:
            import tensorflow as tf
            Interpreter = tf.lite.Interpreter

        self.interpreter = Interpreter(
            model_path=str(self.model_path),
            num_threads=settings.NUM_THREADS,
        )
        self.interpreter.allocate_tensors()
        self.input_details = self.interpreter.get_input_details()
        self.output_details = self.interpreter.get_output_details()

        # Detect if this is an ImageNet model (1000 output classes)
        output_shape = self.output_details[0]["shape"]
        if len(output_shape) >= 2 and output_shape[-1] == 1000:
            self._is_imagenet = True

        self._loaded = True

    def predict(self, input_data: np.ndarray) -> np.ndarray:
        """Run inference. Returns 9-class archaeological category probabilities."""
        if not self._loaded:
            raise RuntimeError("Model not loaded. Call load() first.")

        if settings.USE_MOCK_MODEL:
            return self.interpreter.predict(input_data)

        self.interpreter.set_tensor(self.input_details[0]["index"], input_data)
        self.interpreter.invoke()
        raw_output = self.interpreter.get_tensor(self.output_details[0]["index"])
        imagenet_probs = raw_output[0]

        if self._is_imagenet:
            # Apply softmax if output is logits
            if imagenet_probs.max() > 10.0 or imagenet_probs.min() < -10.0:
                imagenet_probs = _softmax(imagenet_probs)
            elif imagenet_probs.min() < 0:
                imagenet_probs = _softmax(imagenet_probs)

            from app.cv.imagenet_mapping import map_imagenet_to_artifacts
            return map_imagenet_to_artifacts(imagenet_probs)
        else:
            # Direct 9-class artifact model
            return imagenet_probs

    def unload(self):
        self.interpreter = None
        self._loaded = False
        self._is_imagenet = False


def _softmax(x):
    e = np.exp(x - np.max(x))
    return e / e.sum()
