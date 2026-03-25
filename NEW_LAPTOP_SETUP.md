# Project Setup & Installation Guide

This guide will help you set up the **Plant Disease Detection & Pest Analysis System** on your new laptop.

## 1. Project Overview
This project uses Deep Learning to detect diseases in plants from images. It includes a training module, a prediction engine, and a web dashboard for real-time analysis.

### Key Components:
- **ML Models**: `plant_disease_model.h5` (CNN) and `plant_disease_ann.h5` (ANN).
- **Dashboard**: A Flask web app (`dashboard.py`) to view results and upload images.
- **Hardware Link**: Scripts to transfer images from an Android phone/drone via ADB and USB.
- **Pesticide Database**: `pesticides.json` provides recommendations based on the detected disease.

---

## 2. Installation Steps (New Laptop)

### Step A: Install Python
Download and install **Python 3.10** from [python.org](https://www.python.org/downloads/). 
> **Important:** During installation, check the box that says **"Add Python to PATH"**.

### Step B: Create a Virtual Environment
Open a terminal (Command Prompt or PowerShell) inside the project folder and run:
```bash
python -m venv venv
```

### Step C: Activate the Environment
- **Command Prompt**: `venv\Scripts\activate`
- **PowerShell**: `.\venv\Scripts\Activate.ps1`

### Step D: Install Packages
Run the following command to install all necessary libraries:
```bash
pip install -r requirements.txt
```

---

## 3. Configuration Fix
In `dashboard.py`, there is a line that points to the Python path. You need to update it for your new laptop.

1. Open `dashboard.py`.
2. Find line 44: `venv_python = r"c:\ml_env\Scripts\python.exe"`
3. Change it to point to your new virtual environment:
   ```python
   venv_python = os.path.join(os.getcwd(), "venv", "Scripts", "python.exe")
   ```

---

## 4. How to Run the Project

### Running the Dashboard
1. Simply double-click `run_dashboard.bat`.
2. Or run manually:
   ```bash
   python dashboard.py
   ```
3. Open your browser and go to: `http://127.0.0.1:5000`

### Running Manual Predictions
Double-click `predict.bat` or run:
```bash
python predict.py <path_to_image>
```

### Training the Model
If you add new data to the `dataset` folder, run:
```bash
python train_model.py
```

---

## 5. Hardware Integration (Optional)
If you are using the ESP32 and Phone transfer:
1. Ensure your phone is in **Developer Mode** with **USB Debugging** ON.
2. Connect the phone via USB.
3. Run `start_usb_transfer.bat` or `python image_transfer.py`.
