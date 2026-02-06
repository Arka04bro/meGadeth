"""
Fine-tune MobileNetV3-Small for archaeological artifact classification.
Run this on a desktop machine with a GPU (not the Pi).

Dataset structure expected:
    dataset/
        pottery/
            img001.jpg
            img002.jpg
            ...
        tools/
        bones/
        coins/
        textiles/
        metal/
        stone/
        glass/
        organic/

Usage:
    pip install tensorflow
    python ml/train_model.py --data_dir ./dataset --epochs 30
"""
import argparse
import sys
from pathlib import Path

try:
    import tensorflow as tf
except ImportError:
    print("TensorFlow is required. Install with: pip install tensorflow")
    sys.exit(1)

CLASSES = ["pottery", "tools", "bones", "coins", "textiles", "metal", "stone", "glass", "organic"]
IMG_SIZE = 224
BATCH_SIZE = 32


def build_model(num_classes: int) -> tf.keras.Model:
    base = tf.keras.applications.MobileNetV3Small(
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
        weights="imagenet",
        include_top=False,
        pooling="avg",
    )
    base.trainable = False

    model = tf.keras.Sequential([
        base,
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(num_classes, activation="softmax"),
    ])
    return model


def main():
    parser = argparse.ArgumentParser(description="Train artifact classifier")
    parser.add_argument("--data_dir", type=str, required=True, help="Path to dataset directory")
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--fine_tune_epochs", type=int, default=15)
    parser.add_argument("--output", type=str, default="ml/models/artifact_classifier.keras")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    if not data_dir.exists():
        print(f"Dataset directory not found: {data_dir}")
        sys.exit(1)

    # Data loading with augmentation
    train_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="training",
        seed=42,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        label_mode="categorical",
    )

    val_ds = tf.keras.utils.image_dataset_from_directory(
        data_dir,
        validation_split=0.2,
        subset="validation",
        seed=42,
        image_size=(IMG_SIZE, IMG_SIZE),
        batch_size=BATCH_SIZE,
        label_mode="categorical",
    )

    # Augmentation
    augmentation = tf.keras.Sequential([
        tf.keras.layers.RandomFlip("horizontal_and_vertical"),
        tf.keras.layers.RandomRotation(0.3),
        tf.keras.layers.RandomZoom(0.2),
        tf.keras.layers.RandomBrightness(0.2),
        tf.keras.layers.RandomContrast(0.2),
    ])

    train_ds = train_ds.map(lambda x, y: (augmentation(x, training=True), y))

    # Normalize to [0, 1]
    normalize = tf.keras.layers.Rescaling(1.0 / 255)
    train_ds = train_ds.map(lambda x, y: (normalize(x), y))
    val_ds = val_ds.map(lambda x, y: (normalize(x), y))

    train_ds = train_ds.prefetch(tf.data.AUTOTUNE)
    val_ds = val_ds.prefetch(tf.data.AUTOTUNE)

    num_classes = len(train_ds.class_names)
    print(f"Classes: {train_ds.class_names}")
    print(f"Num classes: {num_classes}")

    # Phase 1: Train classification head
    print("\n--- Phase 1: Training classification head ---")
    model = build_model(num_classes)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    model.fit(train_ds, validation_data=val_ds, epochs=args.epochs)

    # Phase 2: Fine-tune
    print("\n--- Phase 2: Fine-tuning ---")
    model.layers[0].trainable = True
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-5),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    model.fit(train_ds, validation_data=val_ds, epochs=args.fine_tune_epochs)

    # Save
    model.save(args.output)
    print(f"\nModel saved to {args.output}")
    print("Run convert_to_tflite.py to convert for Raspberry Pi deployment.")


if __name__ == "__main__":
    main()
