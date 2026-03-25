# How to Connect Phone to Laptop for Image Transfer

This guide explains how to set up the connection between your Android phone (using Termux) and your Laptop to send images for analysis.

## Prerequisites

1.  **Wi-Fi**: Both your Phone and Laptop must be connected to the **same Wi-Fi network**.
2.  **Termux**: You must have the **Termux** app installed on your Android phone.
3.  **Python on Phone**: Python must be installed in Termux.
    *   `pkg update && pkg upgrade`
    *   `pkg install python`

## Step 1: Start the Server on Laptop

1.  Open your terminal or command prompt on the laptop.
2.  Navigate to the project folder (`Subhalakhsmi`). (e.g., `cd Desktop\Subhalakhsmi`)
3.  Run the receiver script:
    ```bash
    python image_receiver.py
    ```
4.  **Note the IP Address**: The script will print something like:
    ```

    🚀 Receiver/Server Started!
    📡 IP Address: 192.168.220.34 (Use this in your phone script)
    ```
    *Keep this IP address handy (e.g., `192.168.220.34`).*

## Step 2: Prepare the Phone (Termux)

1.  **Open Termux** on your phone.
2.  **Grant Storage Permission** (if not done already):
    ```bash
    termux-setup-storage
    ```
    *Allow the permission when prompted.*
3.  **Install Python** (if not done already):
    ```bash
    pkg install python
    ```

## Step 3: Get the Script on the Phone

You need the `termux_sender.py` file on your phone. You can create it directly in Termux:

1.  In Termux, create the file:
    ```bash
    nano termux_sender.py
    ```
    *(If `nano` is not found, install it with `pkg install nano`)*
2.  **Paste the code** from `termux_sender.py` (from your laptop) into this file.
    *   *Tip: Use WhatsApp Web or Email to send the code to your phone, then copy and paste it into Termux.*
3.  Save and exit (`Ctrl+O`, `Enter`, `Ctrl+X`).

## Step 4: Run the Sender on Phone

1.  Run the script, providing your **Laptop's IP** as an argument:
    ```bash
    python termux_sender.py <LAPTOP_IP>
    ```
    *Replace `<LAPTOP_IP>` with the IP you noted in Step 1.*
    
    *Example:*
    ```bash
    python termux_sender.py 192.168.220.34
    ```

2.  The script will say:
    ```
    👀 Monitoring /storage/emulated/0/Pictures
    🎯 Target: 192.168.1.5:5001
    ```

## Step 5: Test the Connection

1.  Open your phone's **Camera app** (or use any app that saves images to the `Pictures` folder - ensure you know which folder the camera saves to. Default is usually `/storage/emulated/0/DCIM/Camera` or similar. The script monitors `/storage/emulated/0/Pictures` by default. You might need to adjust `WATCH_DIR` in `termux_sender.py` if your camera saves elsewhere.)
    > **Tip**: Taking a screenshot usually saves to `/storage/emulated/0/Pictures/Screenshots`, which might work!
2.  Take a new photo or screenshot.
3.  Watch the **Termux** screen: It should say `📸 New image detected` and `✅ Sent ... successfully`.
4.  Watch the **Laptop** screen: It should say `⬇️ Receiving ...` and `✅ Image saved`.

## Troubleshooting

*   **Connection Refused**: 
    *   Check if the IP address is correct.
    *   Ensure the Laptop's firewall is not blocking **Port 5001**.
    *   Ensure both devices are on the exact same Wi-Fi network.
*   **Permission Denied**: 
    *   Run `termux-setup-storage` again in Termux.
    *   Check Android Settings > Apps > Termux > Permissions > Storage.
