
import os
import json
import tensorflow as tf

from tensorflow.keras import layers, models
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# -------------------------------
# CONFIGURATION
# -------------------------------

DATASET_PATH = "dataset"
MODEL_PATH = "models/quality_model.keras"

IMAGE_SIZE = (224, 224)
BATCH_SIZE = 16
EPOCHS = 10

os.makedirs("models", exist_ok=True)

# -------------------------------
# LOAD DATASET
# -------------------------------

train_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="training",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

validation_data = tf.keras.utils.image_dataset_from_directory(
    DATASET_PATH,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE
)

class_names = train_data.class_names

print("Detected classes:", class_names)

# Save class labels
with open("models/class_names.json", "w") as f:
    json.dump(class_names, f)

# -------------------------------
# DATA AUGMENTATION
# -------------------------------

augmentation = models.Sequential([
    layers.RandomFlip("horizontal"),
    layers.RandomRotation(0.05),
    layers.RandomZoom(0.1)
])

# -------------------------------
# LOAD PRETRAINED MODEL
# -------------------------------

base_model = MobileNetV2(
    input_shape=(224, 224, 3),
    include_top=False,
    weights="imagenet"
)

base_model.trainable = False

# -------------------------------
# BUILD MODEL
# -------------------------------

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

# -------------------------------
# COMPILE MODEL
# -------------------------------

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
    loss="sparse_categorical_crossentropy",
    metrics=["accuracy"]
)

model.summary()

# -------------------------------
# TRAIN MODEL
# -------------------------------

history = model.fit(
    train_data,
    validation_data=validation_data,
    epochs=EPOCHS
)

# -------------------------------
# SAVE MODEL
# -------------------------------

model.save(MODEL_PATH)

print("\nModel training completed!")
print("Model saved at:", MODEL_PATH)
print("Classes:", class_names)
