@echo off
echo Starting Dashboard...
start http://127.0.0.1:5000
start "Image Receiver" cmd /k c:\ml_env\Scripts\python image_receiver.py
c:\ml_env\Scripts\python dashboard.py
pause
