import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import os
import matplotlib.pyplot as plt

# --- Configuration ---
# --- Configuration ---
DATASET_DIR = 'dataset'
IMG_SIZE = (128, 128) # Reduced size for speed (was 224)
BATCH_SIZE = 16 # Smaller batch size for less memory
EPOCHS = 10 # More epochs for better accuracy
CNN_MODEL_NAME = 'plant_disease_model.h5'
ANN_MODEL_NAME = 'plant_disease_ann.h5'

def build_cnn(input_shape, num_classes):
    print("🏗️ Building CNN Model...")
    model = Sequential([
        # Block 1
        Conv2D(32, (3, 3), activation='relu', input_shape=input_shape),
        MaxPooling2D(2, 2),
        
        # Block 2
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        # Block 3
        Conv2D(128, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        # Dense Layers
        Flatten(),
        Dense(512, activation='relu'),
        Dropout(0.5), # Prevents overfitting
        Dense(num_classes, activation='softmax') # Output layer
    ])
    model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
    return model

def build_ann(input_shape, num_classes):
    print("🏗️ Building ANN Model...")
    model = Sequential([
        Flatten(input_shape=input_shape), # Flatten 128x128x3 image into a single vector
        Dense(512, activation='relu'),
        Dropout(0.3),
        Dense(256, activation='relu'),
        Dropout(0.3),
        Dense(128, activation='relu'),
        Dense(num_classes, activation='softmax')
    ])
    model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])
    return model

def train():
    if not os.path.exists(DATASET_DIR):
        print(f"❌ Error: Dataset folder '{DATASET_DIR}' not found!")
        print("   Please create a folder named 'dataset' and put your class folders inside it.")
        print("   Example: dataset/Healthy, dataset/Rust, dataset/Pest_A")
        return

    print("📊 Loading Dataset...")
    
    # Data Augmentation (makes model stronger with limited data)
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest',
        validation_split=0.2 # Use 20% for validation
    )

    train_generator = train_datagen.flow_from_directory(
        DATASET_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='training'
    )

    validation_generator = train_datagen.flow_from_directory(
        DATASET_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        subset='validation'
    )

    num_classes = len(train_generator.class_indices)
    print(f"✅ Found {num_classes} classes: {list(train_generator.class_indices.keys())}")

    # Save Class Indices IMMEDIATELY (CRITICAL for correct prediction)
    import json
    with open('class_indices.json', 'w') as f:
        json.dump(train_generator.class_indices, f)
    print("💾 Class indices saved as class_indices.json")

    input_shape = (IMG_SIZE[0], IMG_SIZE[1], 3)

    # --- Train CNN ---
    cnn_model = build_cnn(input_shape, num_classes)
    print("\n🚀 Starting Training: CNN Model...")
    cnn_history = cnn_model.fit(
        train_generator,
        steps_per_epoch=train_generator.samples // BATCH_SIZE,
        validation_data=validation_generator,
        validation_steps=validation_generator.samples // BATCH_SIZE,
        epochs=EPOCHS
    )
    cnn_model.save(CNN_MODEL_NAME)
    print(f"💾 CNN Model saved as {CNN_MODEL_NAME}")

    # --- Train ANN ---
    ann_model = build_ann(input_shape, num_classes)
    print("\n🚀 Starting Training: ANN Model...")
    ann_history = ann_model.fit(
        train_generator,
        steps_per_epoch=train_generator.samples // BATCH_SIZE,
        validation_data=validation_generator,
        validation_steps=validation_generator.samples // BATCH_SIZE,
        epochs=EPOCHS
    )
    ann_model.save(ANN_MODEL_NAME)
    print(f"💾 ANN Model saved as {ANN_MODEL_NAME}")

    # --- Compare Results ---
    print("\n📊 Generating Comparison Plots...")
    epochs_range = range(EPOCHS)

    plt.figure(figsize=(12, 5))

    # Plot Accuracy Comparison
    plt.subplot(1, 2, 1)
    plt.plot(epochs_range, cnn_history.history['accuracy'], label='CNN Training Acc', linestyle='-')
    plt.plot(epochs_range, cnn_history.history['val_accuracy'], label='CNN Validation Acc', linestyle='--')
    plt.plot(epochs_range, ann_history.history['accuracy'], label='ANN Training Acc', linestyle='-')
    plt.plot(epochs_range, ann_history.history['val_accuracy'], label='ANN Validation Acc', linestyle='--')
    plt.legend(loc='lower right')
    plt.title('Accuracy Comparison: CNN vs ANN')
    plt.xlabel('Epochs')
    plt.ylabel('Accuracy')

    # Plot Loss Comparison
    plt.subplot(1, 2, 2)
    plt.plot(epochs_range, cnn_history.history['loss'], label='CNN Training Loss', linestyle='-')
    plt.plot(epochs_range, cnn_history.history['val_loss'], label='CNN Validation Loss', linestyle='--')
    plt.plot(epochs_range, ann_history.history['loss'], label='ANN Training Loss', linestyle='-')
    plt.plot(epochs_range, ann_history.history['val_loss'], label='ANN Validation Loss', linestyle='--')
    plt.legend(loc='upper right')
    plt.title('Loss Comparison: CNN vs ANN')
    plt.xlabel('Epochs')
    plt.ylabel('Loss')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    train()
