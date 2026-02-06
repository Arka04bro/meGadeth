"""
Download MobileNetV3-Small pretrained on ImageNet and convert to TFLite.
Run this on a desktop machine (not the Pi).

Usage:
    pip install tensorflow
    python ml/download_pretrained.py
"""
import sys
from pathlib import Path

try:
    import tensorflow as tf
except ImportError:
    print("TensorFlow is required. Install with: pip install tensorflow")
    sys.exit(1)


def main():
    output_dir = Path(__file__).parent / "models"
    output_dir.mkdir(exist_ok=True)

    print("Loading MobileNetV3-Small with ImageNet weights...")
    model = tf.keras.applications.MobileNetV3Small(
        input_shape=(224, 224, 3),
        weights="imagenet",
        include_top=True,
    )
    print(f"Model loaded. Parameters: {model.count_params():,}")

    print("Converting to TFLite with float16 quantization...")
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    converter.target_spec.supported_types = [tf.float16]
    tflite_model = converter.convert()

    output_path = output_dir / "mobilenetv3_imagenet.tflite"
    with open(output_path, "wb") as f:
        f.write(tflite_model)

    size_mb = len(tflite_model) / (1024 * 1024)
    print(f"Saved to {output_path} ({size_mb:.1f} MB)")
    print("Note: This is an ImageNet model (1000 classes), not an artifact classifier.")
    print("Use train_model.py to fine-tune on archaeological data.")


if __name__ == "__main__":
    main()
