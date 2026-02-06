"""
Convert a trained Keras model to TFLite with quantization.

Usage:
    python ml/convert_to_tflite.py --input ml/models/artifact_classifier.keras
    python ml/convert_to_tflite.py --input ml/models/artifact_classifier.keras --quantize int8
"""
import argparse
import sys
from pathlib import Path

try:
    import tensorflow as tf
except ImportError:
    print("TensorFlow is required. Install with: pip install tensorflow")
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Convert Keras model to TFLite")
    parser.add_argument("--input", type=str, required=True, help="Path to .keras model")
    parser.add_argument(
        "--quantize", type=str, default="float16",
        choices=["float16", "int8_dynamic", "none"],
        help="Quantization mode",
    )
    parser.add_argument("--output", type=str, default=None, help="Output .tflite path")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Model not found: {input_path}")
        sys.exit(1)

    if args.output:
        output_path = Path(args.output)
    else:
        output_path = input_path.with_suffix(".tflite")

    print(f"Loading model from {input_path}...")
    model = tf.keras.models.load_model(str(input_path))

    converter = tf.lite.TFLiteConverter.from_keras_model(model)

    if args.quantize == "float16":
        print("Applying float16 quantization...")
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        converter.target_spec.supported_types = [tf.float16]
    elif args.quantize == "int8_dynamic":
        print("Applying int8 dynamic range quantization...")
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
    else:
        print("No quantization applied.")

    tflite_model = converter.convert()

    with open(output_path, "wb") as f:
        f.write(tflite_model)

    size_mb = len(tflite_model) / (1024 * 1024)
    print(f"Saved to {output_path} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
