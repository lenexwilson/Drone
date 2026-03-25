from PIL import Image, ImageDraw
import os
import random

CLASSES = {
    "Healthy": (34, 139, 34),   # Forest Green
    "Rust": (139, 69, 19),      # Saddle Brown
    "Pest_A": (255, 69, 0)      # Red Orange
}

IMG_SIZE = (224, 224)
SAMPLES_PER_CLASS = 20

def generate_images():
    print("🎨 Generating Synthetic Data for Testing...")
    
    for class_name, color in CLASSES.items():
        folder = os.path.join("dataset", class_name)
        if not os.path.exists(folder):
            os.makedirs(folder)
            
        print(f"   Creating {SAMPLES_PER_CLASS} images for {class_name}...")
        
        for i in range(SAMPLES_PER_CLASS):
            # Create a base image with slight color variation
            r = max(0, min(255, color[0] + random.randint(-30, 30)))
            g = max(0, min(255, color[1] + random.randint(-30, 30)))
            b = max(0, min(255, color[2] + random.randint(-30, 30)))
            
            img = Image.new('RGB', IMG_SIZE, (r, g, b))
            d = ImageDraw.Draw(img)
            
            # Add some random noise/shapes
            for _ in range(5):
                x1 = random.randint(0, IMG_SIZE[0])
                y1 = random.randint(0, IMG_SIZE[1])
                x2 = x1 + random.randint(10, 50)
                y2 = y1 + random.randint(10, 50)
                d.rectangle([x1, y1, x2, y2], fill=(255, 255, 255, 128))

            filename = f"synthetic_{i}.jpg"
            img.save(os.path.join(folder, filename))
            
    print("\n✅ Data Generation Complete!")
    print("   You now have 20 images per class.")

if __name__ == "__main__":
    generate_images()
