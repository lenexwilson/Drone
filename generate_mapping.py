
import os
import json

DATASET_DIR = 'dataset'
MAPPING_FILE = 'class_indices.json'

def create_mapping():
    if not os.path.exists(DATASET_DIR):
        print(f"❌ '{DATASET_DIR}' not found.")
        return

    # Get sorted list of subdirectories (classes)
    classes = sorted([d for d in os.listdir(DATASET_DIR) if os.path.isdir(os.path.join(DATASET_DIR, d))])
    
    if not classes:
        print("❌ No class folders found in dataset.")
        return

    # Create mapping: { "Class_Name": index }
    class_indices = {cls: idx for idx, cls in enumerate(classes)}
    
    print(f"✅ Found {len(classes)} classes.")
    print(f"   Mapping: {class_indices}")

    try:
        with open(MAPPING_FILE, 'w') as f:
            json.dump(class_indices, f, indent=4)
        print(f"💾 Saved mapping to {MAPPING_FILE}")
    except Exception as e:
        print(f"❌ Failed to save file: {e}")

if __name__ == "__main__":
    create_mapping()
