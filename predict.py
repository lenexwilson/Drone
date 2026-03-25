import tensorflow as tf
import numpy as np
import json
import sys
import os
import io

from tensorflow.keras.preprocessing import image

# --- Configuration ---
MODEL_PATH = 'plant_disease_model.h5'
IMG_SIZE = (128, 128)
PESTICIDE_DB_FILE = 'pesticides.json'

def load_pesticides():
    if not os.path.exists(PESTICIDE_DB_FILE):
        return {}
    with open(PESTICIDE_DB_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

# Helper for safe printing on Windows console
def safe_print(text):
    # Strip emojis/non-ascii for console logs to prevent crashes
    # The JSON output (for dashboard) will still keep the emojis
    try:
        print(text.encode('ascii', 'ignore').decode('ascii'))
    except Exception:
        pass # If printing fails entirely, just ignore

def predict_single_image(img_path):
    if not os.path.exists(MODEL_PATH):
        safe_print("Error: Model not found! Train it first using 'train_model.py'.")
        return None

    # Load Model
    safe_print("Loading Model...")
    model = tf.keras.models.load_model(MODEL_PATH)

    # Load & Preprocess Image
    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) # Create batch axis
    img_array /= 255.0 # Normalize

    # Predict
    safe_print("Analyzing...")
    predictions = model.predict(img_array)
    predicted_class_idx = np.argmax(predictions[0])
    
    # Get Class Names
    # 1. Try to load specific mapping from training
    if os.path.exists('class_indices.json'):
        with open('class_indices.json', 'r') as f:
            class_indices = json.load(f)
        # Flip dictionary: { "Healthy": 0 } -> { 0: "Healthy" }
        class_names = {v: k for k, v in class_indices.items()}
        result = class_names.get(predicted_class_idx, "Unknown")
    
    # 2. Fallback to folder sorting (less reliable)
    elif os.path.exists('dataset'):
        class_names_list = sorted(os.listdir('dataset'))
        if predicted_class_idx < len(class_names_list):
            result = class_names_list[predicted_class_idx]
        else:
            result = "Unknown"
    
    # 3. Last resort
    else:
        safe_print("Warning: 'dataset' folder not found. Cannot determine class names.")
        result = f"Class_{predicted_class_idx}"

    confidence = predictions[0][predicted_class_idx] * 100

    safe_print(f"\nResult: {result} ({confidence:.1f}%)")

    # Recommendation
    # Recommendation & Prognosis
    pesticides = load_pesticides()
    
    # Default values
    treatment = "No specific treatment in database."
    future_risk = "Unknown risk."
    
    if result in pesticides:
        data = pesticides[result]
        # Handle if data is just a string (old format) or dict (new format)
        if isinstance(data, dict):
            treatment = data.get("treatment", treatment)
            future_risk = data.get("future_risk", future_risk)
        else:
            treatment = data
    else:
        # Fallback: Try to guess based on name
        if "healthy" in result.lower():
             treatment = "Plant appears healthy."
             future_risk = "✅ LOW RISK."
        elif "blight" in result.lower():
             treatment = "Generic Blight: Use fungicide (copper/mancozeb)."
             future_risk = "⚠️ HIGH RISK: Fungal infection."
        elif "spot" in result.lower():
             treatment = "Generic Spot: Remove leaves, apply bactericide/fungicide."
             future_risk = "⚠️ MODERATE RISK: Bacterial or fungal spots."
        elif "virus" in result.lower():
             treatment = "Generic Virus: Control vectors (insects), remove plant."
             future_risk = "🚨 HIGH RISK: Viral infection incurable."

    # safe_print(f"Recommendation: {treatment}")
    # safe_print(f"Future Risk: {future_risk}")

    # Save Result to JSON for Dashboard
    output_data = {
        "image": os.path.basename(img_path),
        "prediction": result,
        "confidence": round(float(confidence), 1),
        "recommendation": treatment,
        "prognosis": future_risk
    }
    with open('latest_result.json', 'w') as f:
        json.dump(output_data, f)
    
    return result

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_img = sys.argv[1]
        predict_single_image(target_img)
    else:
        print("Usage: python predict.py <path_to_image>")
