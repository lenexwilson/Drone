
import os
import shutil

DATASET_DIR = 'dataset'
TEST_DIR = 'Test_Images'

def prepare_test_images():
    if not os.path.exists(TEST_DIR):
        os.makedirs(TEST_DIR)

    if not os.path.exists(DATASET_DIR):
        print("❌ Dataset directory not found.")
        return

    print(f"📂 Collecting test images into '{TEST_DIR}'...")
    
    classes = sorted(os.listdir(DATASET_DIR))
    
    count = 0
    for class_name in classes:
        class_path = os.path.join(DATASET_DIR, class_name)
        if os.path.isdir(class_path):
            # Get first image
            images = [f for f in os.listdir(class_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            if images:
                src = os.path.join(class_path, images[0])
                dst = os.path.join(TEST_DIR, f"{class_name}.jpg")
                shutil.copy(src, dst)
                print(f"   ✅ Copied {class_name}")
                count += 1
    
    print(f"\n🎉 Ready! {count} test images are in the '{TEST_DIR}' folder.")

if __name__ == "__main__":
    prepare_test_images()
