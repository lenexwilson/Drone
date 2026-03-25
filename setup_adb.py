import os
import zipfile
import urllib.request
import subprocess
import shutil

ADB_URL = "https://dl.google.com/android/repository/platform-tools-latest-windows.zip"
ZIP_NAME = "platform-tools.zip"
EXTRACT_FOLDER = "adb_tools"

def install_adb():
    adb_path = os.path.join(os.getcwd(), EXTRACT_FOLDER, 'platform-tools', 'adb.exe')
    
    # Check if ADB already exists
    if os.path.exists(adb_path):
        print(f"✅ Found existing ADB at: {adb_path}")
    else:
        print("⬇️ Downloading ADB (Android Debug Bridge)...")
        try:
            urllib.request.urlretrieve(ADB_URL, ZIP_NAME)
            print("✅ Download Complete.")
        except Exception as e:
            print(f"❌ Download Failed: {e}")
            return

        print("📦 Extracting...")
        if os.path.exists(EXTRACT_FOLDER):
            try:
                shutil.rmtree(EXTRACT_FOLDER)
            except PermissionError:
                print("⚠️ Warning: Could not delete old folder (ADB might be running). Continuing...")
        
        with zipfile.ZipFile(ZIP_NAME, 'r') as zip_ref:
            zip_ref.extractall(EXTRACT_FOLDER)
        
        print("✅ Extraction Complete.")
    
    # Run ADB start-server
    print("⚙️ Starting ADB Server...")
    subprocess.run([adb_path, 'start-server'])
    
    # Check devices
    print("📱 Checking for connected devices...")
    subprocess.run([adb_path, 'devices'])

    # Setup Reverse Port Forwarding
    print("🔗 Setting up Reverse Connection (Phone -> Laptop)...")
    result = subprocess.run([adb_path, 'reverse', 'tcp:5000', 'tcp:5000'], capture_output=True, text=True)
    
    if result.returncode == 0:
        print("\n✅ SUCCESS! Connection Established.")
        print("---------------------------------------------------")
        print("IMPORTANT: Try running your Pydroid script now.")
        print("BUT CHANGE THE IP TO: '127.0.0.1'")
        print("---------------------------------------------------")
    else:
        print(f"⚠️ Setup Failed: {result.stderr}")
        print("👉 Make sure USB DEBUGGING is ON in phone settings.")

    # Cleanup
    if os.path.exists(ZIP_NAME):
        os.remove(ZIP_NAME)

if __name__ == "__main__":
    install_adb()
