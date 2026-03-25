import requests
import os
import re

# Base GitHub URL for the PlantVillage dataset
BASE_REPO_URL = "https://github.com/spMohanty/PlantVillage-Dataset/tree/master/raw/color"
RAW_BASE_URL = "https://raw.githubusercontent.com/spMohanty/PlantVillage-Dataset/master/raw/color"

# Mapping: My Class Name -> GitHub Folder Name
CLASS_MAPPING = {
    "Early_Blight": "Potato___Early_blight",
    "Late_Blight": "Potato___Late_blight",
    "Healthy": "Potato___healthy"
}

TARGET_DIR = "dataset"
IMAGES_PER_CLASS = 50  # Get 50 images per class for better accuracy

def get_image_urls(github_folder_url):
    print(f"🔍 Scanning {github_folder_url}...")
    try:
        response = requests.get(github_folder_url)
        if response.status_code != 200:
            print(f"❌ Failed to fetch page: {response.status_code}")
            return []
        
        # Regex to find image links in GitHub HTML
        # Pattern looks for: href="/spMohanty/.../blob/master/.../filename.JPG"
        # We need to extract just the filename
        # Note: This is fragile if GitHub changes HTML, but works for now.
        # GitHub JSON payload is another option but complex.
        # Let's try simple regex on the HTML text.
        
        # Look for .JPG in payload
        matches = re.findall(r'title="(.*?\.(?:JPG|jpg))"', response.text)
        unique_images = list(set(matches))
        
        print(f"   found {len(unique_images)} images.")
        return unique_images
    except Exception as e:
        print(f"❌ Error scanning: {e}")
        return []

def download_images():
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)

    for my_class, github_class in CLASS_MAPPING.items():
        print(f"\n📦 Processing {my_class}...")
        save_folder = os.path.join(TARGET_DIR, my_class)
        os.makedirs(save_folder, exist_ok=True)
        
        # Clean folder first? No, let's keep what we have and add to it.
        # actually, let's clear it to remove duplicate "copies" from before
        # BE CAREFUL: existing real data is good, but copies are bad.
        # Let's delete "copy_*" files first.
        for f in os.listdir(save_folder):
            if f.startswith("copy_"):
                os.remove(os.path.join(save_folder, f))
        
        # 1. Get List of Images
        folder_url = f"{BASE_REPO_URL}/{github_class}"
        image_filenames = get_image_urls(folder_url)
        
        # 2. Download
        count = 0
        for filename in image_filenames:
            if count >= IMAGES_PER_CLASS:
                break
                
            raw_url = f"{RAW_BASE_URL}/{github_class}/{filename}"
            save_path = os.path.join(save_folder, filename)
            
            if os.path.exists(save_path):
                print(f"   Skipping {filename} (exists)")
                count += 1
                continue
                
            try:
                print(f"   Downloading {filename}...")
                img_data = requests.get(raw_url).content
                with open(save_path, 'wb') as f:
                    f.write(img_data)
                count += 1
            except Exception as e:
                print(f"   ❌ Failed {filename}: {e}")

        print(f"✅ {my_class}: Now has {len(os.listdir(save_folder))} images.")

if __name__ == "__main__":
    download_images()
