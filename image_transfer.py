import serial
import time
import subprocess
import os
from datetime import datetime

# --- Configuration ---
# Serial Port Config (ESP32)
SERIAL_PORT = 'COM3'  # Replace with your ESP32's COM port
BAUD_RATE = 115200

# Phone Config (ADB)
PHONE_IMAGE_DIR = '/storage/emulated/0/Pictures'  # Directory on phone where drone saves images
LOCAL_SAVE_DIR = os.path.join(os.getcwd(), 'captured_images') # Local folder to save images

# Trigger Message
TRIGGER_MESSAGE = "New image detected"  # The specific message ESP32 sends

def setup_serial():
    """Initializes the serial connection."""
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print(f"✅ Connected to ESP32 on {SERIAL_PORT}")
        return ser
    except serial.SerialException as e:
        print(f"❌ Could not connect to Serial Port {SERIAL_PORT}: {e}")
        return None

def get_latest_image_path(phone_dir):
    """Gets the path of the latest image file in the specified phone directory using ADB."""
    try:
        # List files by time (-t), 1 per line (-1)
        cmd = ['adb', 'shell', 'ls', '-t', '-1', phone_dir]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"⚠️ ADB Error: {result.stderr.strip()}")
            return None
            
        files = result.stdout.strip().split('\n')
        # Filter for image files (simplified)
        image_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
        
        if not image_files:
            return None
            
        return os.path.join(phone_dir, image_files[0]).replace('\\', '/') # Return latest
    except Exception as e:
        print(f"❌ Error getting latest image: {e}")
        return None

def pull_image(remote_path, local_dir):
    """Pulls a specific file from the phone to the local directory."""
    if not remote_path:
        return
        
    filename = os.path.basename(remote_path)
    local_path = os.path.join(local_dir, filename)
    
    print(f"⬇️ Pulling {filename}...")
    try:
        cmd = ['adb', 'pull', remote_path, local_path]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
        print(f"✅ Image saved to: {local_path}")
        return local_path
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to pull image: {e}")
        return None

def main():
    if not os.path.exists(LOCAL_SAVE_DIR):
        os.makedirs(LOCAL_SAVE_DIR)
        
    print("🚀 Auto-Image Transfer System Started")
    print(f"📂 Monitoring for trigger: '{TRIGGER_MESSAGE}'")
    
    ser = setup_serial()
    if not ser:
        print("💡 Tip: Check your COM port in Device Manager.")
        return

    try:
        while True:
            if ser.in_waiting > 0:
                try:
                    line = ser.readline().decode('utf-8').strip()
                    if line:
                        print(f"📩 Received: {line}")
                        
                    if TRIGGER_MESSAGE in line:
                        print("⚡ Trigger Detected! checking phone...")
                        
                        # Give the phone a moment to finish saving the file if needed
                        time.sleep(1) 
                        
                        latest_image = get_latest_image_path(PHONE_IMAGE_DIR)
                        if latest_image:
                            pulled_path = pull_image(latest_image, LOCAL_SAVE_DIR)
                            if pulled_path:
                                print(f"🎉 Ready for ML Processing: {pulled_path}")
                                # TODO: Add your ML function call here
                                # predict_disease(pulled_path)
                        else:
                            print("⚠️ No images found on phone.")
                            
                except UnicodeDecodeError:
                    pass # Ignore noise
                    
            time.sleep(0.1) # Prevent high CPU usage
            
    except KeyboardInterrupt:
        print("\n👋 Stopping script...")
    finally:
        if ser and ser.is_open:
            ser.close()

if __name__ == "__main__":
    main()
