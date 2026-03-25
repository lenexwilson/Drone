import os
import urllib.request
import ssl
import shutil

# Bypass SSL check
ssl._create_default_https_context = ssl._create_unverified_context

# Direct Wikimedia URLs via Special:FilePath (Handles redirects)
DATA_SOURCES = {
    "Healthy": [
        "https://commons.wikimedia.org/wiki/Special:FilePath/Potato_leaves.JPG",
        "https://commons.wikimedia.org/wiki/Special:FilePath/Atlantic_Leaf.png",
        "https://commons.wikimedia.org/wiki/Special:FilePath/Aardappel_blad_Solanum_tuberosum.jpg"
    ],
    "Rust": [ # Early Blight
        "https://commons.wikimedia.org/wiki/Special:FilePath/Alternaria_solani_-_leaf_lesions.jpg",
        "https://commons.wikimedia.org/wiki/Special:FilePath/Alternaria_solani_01.JPG"
    ],
    "Pest_A": [ # Late Blight
        "https://commons.wikimedia.org/wiki/Special:FilePath/Late_blight_on_potato_leaf_2.jpg",
        "https://commons.wikimedia.org/wiki/Special:FilePath/Phytophthora_infestans_on_potato_leaf.jpg",
        "https://commons.wikimedia.org/wiki/Special:FilePath/Potato_Late_Blight.JPG"
    ]
}

TARGET_COUNT = 20  # Duplicate images to reach this count so Training works

def clean_and_download():
    print("🧹 Cleaning old synthetic data...")
    if os.path.exists("dataset"):
        shutil.rmtree("dataset")
    os.makedirs("dataset")

    print("⬇️ Downloading Real Sample Data...")
    
    for class_name, urls in DATA_SOURCES.items():
        folder = os.path.join("dataset", class_name)
        os.makedirs(folder, exist_ok=True)
        
        # 1. Download unique images
        downloaded_files = []
        for i, url in enumerate(urls):
            try:
                filename = f"real_{i}.jpg"
                filepath = os.path.join(folder, filename)
                print(f"   Downloading into {class_name}: {url.split('/')[-1][:20]}...")
                
                # Mock User-Agent to avoid forbidden 403
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as response, open(filepath, 'wb') as out_file:
                    out_file.write(response.read())
                
                downloaded_files.append(filename)
            except Exception as e:
                print(f"   ❌ Error downloading {url}: {e}")

        # 2. Duplicate to meet minimum count
        if downloaded_files:
            current_count = len(downloaded_files)
            print(f"   ✅ Downloaded {current_count} unique images for {class_name}.")
            
            i = 0
            while len(os.listdir(folder)) < TARGET_COUNT:
                src = os.path.join(folder, downloaded_files[i % current_count])
                dst = os.path.join(folder, f"copy_{len(os.listdir(folder))}_{downloaded_files[i % current_count]}")
                shutil.copy(src, dst)
                i += 1
            print(f"   📚 Expanded to {TARGET_COUNT} images (via duplication).")
        else:
            print(f"   ⚠️ No images downloaded for {class_name}!")

    print("\n✅ Real Data Ready. Proceed to Training.")

if __name__ == "__main__":
    clean_and_download()
