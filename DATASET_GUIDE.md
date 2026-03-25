# 🌿 How to Get the Best "PlantVillage" Dataset

For maximum accuracy, you should use the **PlantVillage** dataset. It contains thousands of professional images.

## Step 1: Download from Kaggle
I recommend this specific version from Kaggle (it's clean and ready to use based on your request for "all" diseases, but let's start with Potato):

**🔗 Link:** [PlantVillage Dataset on Kaggle](https://www.kaggle.com/datasets/emmarex/plantdisease)
*(You may need to create a free Kaggle account)*

Alternatively, download this direct smaller copy for just Potatoes if you want to save time:
**🔗 Link:** [Potato Disease Leaf Dataset](https://www.kaggle.com/datasets/arjuntejaswi/plant-village-potato-images)

## Step 2: Extract the Files
1.  Download the `.zip` file.
2.  Extract it.
3.  You will see folders like:
    *   `Potato___Early_blight`
    *   `Potato___Late_blight`
    *   `Potato___healthy`
    *(and many others if you downloaded the full set)*

## Step 3: Put into Project
1.  Open your project folder: `c:\Users\lenex\OneDrive\Desktop\Subhalakhsmi`
2.  Open the `dataset` folder.
3.  **Delete** the current `Early_Blight`, `Late_Blight`, and `Healthy` folders (my small sample ones).
4.  **Copy-Paste** the new folders (`Potato___Early_blight`, etc.) from your download into this `dataset` folder.

## Step 4: Retrain
Double-click **`train.bat`**.
*   The AI will automatically detect the new folders.
*   It will train a much smarter model.
*   The Dashboard will automatically use the new names!
