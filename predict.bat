@echo off
if "%~1"=="" (
    echo Usage: Drag and drop an image file onto this script.
    echo Or run: predict.bat path/to/image.jpg
    pause
    exit /b
)

echo Analyzing Image: %1
c:\ml_env\Scripts\python predict.py %1
pause
