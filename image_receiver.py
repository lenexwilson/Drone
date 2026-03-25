import socket
import os
import struct
import subprocess

# Configuration
HOST = '0.0.0.0'  # Listen on all available network interfaces
PORT = 5001       # Port to listen on (must match the sender)
SAVE_DIR = os.path.join(os.getcwd(), 'captured_images')

def recv_all(sock, size):
    """Helper to receive exactly 'size' bytes."""
    data = b''
    while len(data) < size:
        packet = sock.recv(size - len(data))
        if not packet:
            return None
        data += packet
    return data

def main():
    if not os.path.exists(SAVE_DIR):
        os.makedirs(SAVE_DIR)

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server.bind((HOST, PORT))
    except Exception as e:
        print(f"❌ Error binding to port {PORT}: {e}")
        return

    server.listen(5)
    
    # Get local IP to show the user
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f"🚀 Receiver/Server Started!")
        print(f"📡 IP Address: {local_ip} (Use this in your phone script)")
        print(f"🔌 Port: {PORT}")
        print(f"📂 Saving images to: {SAVE_DIR}")
        print("Waiting for connection...")
    except:
        print(f"🚀 Server Started on Port {PORT}. Waiting...")

    try:
        while True:
            client_sock, addr = server.accept()
            print(f"⚡ Connection from {addr[0]}")

            try:
                # 1. Read the Trigger Message Length (4 bytes int)
                msg_len_data = recv_all(client_sock, 4)
                if not msg_len_data:
                    break
                msg_len = struct.unpack('>I', msg_len_data)[0]

                # 2. Read the Trigger Message
                trigger_msg = recv_all(client_sock, msg_len).decode('utf-8')
                print(f"📩 Message: {trigger_msg}")

                # 3. Read Image Name Length (4 bytes int)
                name_len_data = recv_all(client_sock, 4)
                name_len = struct.unpack('>I', name_len_data)[0]

                # 4. Read Image Name
                image_name = recv_all(client_sock, name_len).decode('utf-8')

                # 5. Read Image Size (8 bytes long long)
                img_size_data = recv_all(client_sock, 8)
                img_size = struct.unpack('>Q', img_size_data)[0]

                print(f"⬇️ Receiving {image_name} ({img_size/1024:.2f} KB)...")

                # 6. Read Image Data
                img_data = recv_all(client_sock, img_size)
                
                # Save the file
                save_path = os.path.join(SAVE_DIR, image_name)
                with open(save_path, 'wb') as f:
                    f.write(img_data)
                
                print(f"✅ Image saved: {save_path}")
                
                # Trigger ML Prediction
                print("🧠 Analysis starting...")
                try:
                    # Use the virtual environment python we created
                    venv_python = r"c:\ml_env\Scripts\python.exe"
                    predict_script = "predict.py"
                    
                    if os.path.exists(venv_python) and os.path.exists(predict_script):
                        subprocess.run([venv_python, predict_script, save_path], check=True)
                    else:
                        print("⚠️ ML Environment not found. Skipping prediction.")
                except Exception as e:
                    print(f"❌ ML Error: {e}")

            except Exception as e:
                print(f"❌ Error during reception: {e}")
            finally:
                client_sock.close()
                print("Waiting for next connection...")

    except KeyboardInterrupt:
        print("\n👋 Stopping server...")
    finally:
        server.close()

if __name__ == "__main__":
    main()
