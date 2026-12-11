
import os
import json
from pathlib import Path

import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# --------------------------------
# CONFIGURATION
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR.parent / "new_dataset"

MODEL_PATH = BASE_DIR / "models" / "quality_model_new.keras"
LABELS_PATH = BASE_DIR / "models" / "class_names_new.json"

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 8
EPOCHS = 15
SEED = 42

# --------------------------------
# CHECK DATASET
# --------------------------------

if not DATASET_PATH.exists():
    raise FileNotFoundError(
        f"Dataset folder not found: {DATASET_PATH}"
    )

for folder in ["Good", "Defective"]:
    folder_path = DATASET_PATH / folder

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Missing dataset folder: {folder_path}"
        )

    image_count = sum(
        1 for file in folder_path.iterdir()
        if file.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
    )

    print(f"{folder}: {image_count} images")

    if image_count < 2:
        raise ValueError(
            f"Add more images to the {folder} folder."
        )

# --------------------------------
# LOAD DATASET
# --------------------------------

train_data = tf.keras.utils.image_dataset_from_directory(
    str(DATASET_PATH),
    validation_split=0.2,
    subset="training",
    seed=SEED,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int"
)

validation_data = tf.keras.utils.image_dataset_from_directory(
    str(DATASET_PATH),
    validation_split=0.2,
    subset="validation",
    seed=SEED,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    label_mode="int"
)

class_names = train_data.class_names

print("Detected classes:", class_names)

if sorted(class_names) != ["Defective", "Good"]:
    raise ValueError(
        "Dataset must contain exactly Good and Defective folders."
    )

# Improve input pipeline performance
AUTOTUNE = tf.data.AUTOTUNE

train_data = train_data.prefetch(AUTOTUNE)
validation_data = validation_data.prefetch(AUTOTUNE)

# --------------------------------
# DATA AUGMENTATION
# --------------------------------

augmentation = models.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.05),
    layers.RandomZoom(0.1)
])

# --------------------------------
# PRETRAINED MODEL
# --------------------------------

base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

# --------------------------------
# BUILD MODEL
# --------------------------------

inputs = layers.Input(shape=(224, 224, 3))

x = augmentation(inputs)
x = preprocess_input(x)

x = base_model(x, training=False)

x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.3)(x)

outputs = layers.Dense(
    len(class_names),
    activation="softmax"
)(x)

model = models.Model(inputs, outputs)

# --------------------------------
# COMPILE MODEL
# --------------------------------

model.compile(
    optimizer=tf.keras.optimizers.Adam(
        learning_rate=0.001
    ),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# --------------------------------
# TRAIN MODEL
# --------------------------------

history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS
)

# --------------------------------
# SAVE MODEL AND LABELS
# --------------------------------

MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

model.save(MODEL_PATH)

with open(LABELS_PATH, "w", encoding="utf-8") as file:
    json.dump(class_names, file)

print("\nTraining completed!")
print("New model:", MODEL_PATH)
print("New labels:", LABELS_PATH)
print("Classes:", class_names)

print(
    "Final training accuracy:",
    round(history.history["accuracy"][-1] * 100, 2), "%"
)

print(
    "Final validation accuracy:",
    round(history.history["val_accuracy"][-1] * 100, 2), "%"
)
