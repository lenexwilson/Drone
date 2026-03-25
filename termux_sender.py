import os
import time
import socket
import struct
import sys

# --- Configuration ---
# Laptop's IP Address (Check the output of image_receiver.py)
TARGET_IP = '127.0.0.1' # <--- USE THIS FOR ADB REVERSE CONNECTION
TARGET_PORT = 5001

# Folder to monitor on the Phone
# Termux usually can access shared storage at /sdcard/
WATCH_DIR = '/storage/emulated/0/Pictures' 

# Trigger Message to send
TRIGGER_MSG = "New Image Captured"

def send_image(filepath):
    """Connects to server and sends the file."""
    if not os.path.exists(filepath):
        print(f"Skipping {filepath} - not found.")
        return

    print(f"Attempting to send: {os.path.basename(filepath)}")
    
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(10) # 10s timeout
        sock.connect((TARGET_IP, TARGET_PORT))
        
        # Prepare Data
        filename = os.path.basename(filepath)
        trigger_bytes = TRIGGER_MSG.encode('utf-8')
        name_bytes = filename.encode('utf-8')
        file_size = os.path.getsize(filepath)
        
        with open(filepath, 'rb') as f:
            file_data = f.read()

        # Protocol: 
        # [Msg Len (4)] + [Msg Body] + [Name Len (4)] + [Name Body] + [Img Size (8)] + [Img Data]
        
        # 1. Trigger Message
        sock.sendall(struct.pack('>I', len(trigger_bytes)))
        sock.sendall(trigger_bytes)
        
        # 2. Filename
        sock.sendall(struct.pack('>I', len(name_bytes)))
        sock.sendall(name_bytes)
        
        # 3. Image Data
        sock.sendall(struct.pack('>Q', file_size))
        sock.sendall(file_data)
        
        print(f"✅ Sent {filename} successfully!")
        
    except Exception as e:
        print(f"❌ Failed to send: {e}")
    finally:
        sock.close()

def main():
    if len(sys.argv) > 1:
        global TARGET_IP
        TARGET_IP = sys.argv[1]
        print(f"Overriding Target IP to: {TARGET_IP}")

    print(f"👀 Monitoring {WATCH_DIR}")
    print(f"🎯 Target: {TARGET_IP}:{TARGET_PORT}")
    print("Take a photo to test...")

    # Initial set of files
    try:
        existing_files = set(os.listdir(WATCH_DIR))
        print(f"📂 Found {len(existing_files)} existing files in {WATCH_DIR}")
    except FileNotFoundError:
        print(f"❌ Error: Directory {WATCH_DIR} not found. Did you run 'termux-setup-storage'?")
        return
    except PermissionError:
        print(f"❌ Error: Permission denied accessing {WATCH_DIR}. App needs Storage Permission.")
        return

    try:
        while True:
            current_files = set(os.listdir(WATCH_DIR))
            new_files = current_files - existing_files
            
            for filename in new_files:
                if filename.lower().endswith(('.jpg', '.jpeg', '.png')):
                    filepath = os.path.join(WATCH_DIR, filename)
                    
                    # Wait a moment for file write to complete
                    initial_size = -1
                    while True:
                        try:
                            size = os.path.getsize(filepath)
                            if size == initial_size and size > 0:
                                break
                            initial_size = size
                            time.sleep(0.5)
                        except OSError:
                            pass
                            
                    print(f"📸 New image detected: {filename}")
                    send_image(filepath)
            
            existing_files = current_files
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n👋 Monitoring stopped.")

if __name__ == "__main__":
    main()
