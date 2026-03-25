from flask import Flask, render_template, jsonify, send_from_directory, request
import os
import json
import time
import subprocess

app = Flask(__name__)
RESULT_FILE = 'latest_result.json'
IMAGE_DIR = 'captured_images'

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/data')
def get_data():
    if os.path.exists(RESULT_FILE):
        try:
            with open(RESULT_FILE, 'r') as f:
                data = json.load(f)
            return jsonify(data)
        except:
            return jsonify({})
    return jsonify({})

@app.route('/images/<filename>')
def get_image(filename):
    return send_from_directory(IMAGE_DIR, filename)

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    if file:
        filepath = os.path.join(IMAGE_DIR, file.filename)
        file.save(filepath)
        
        # Run prediction
        try:
            # Use the python executable from the virtual environment in the current folder
            venv_python = os.path.join(os.getcwd(), "venv", "Scripts", "python.exe")
            if not os.path.exists(venv_python):
                # Fallback to system python if venv doesn't exist (though venv is recommended)
                venv_python = "python"

            predict_script = "predict.py"
            subprocess.run([venv_python, predict_script, filepath], check=True)
            
            # Read back the result
            if os.path.exists(RESULT_FILE):
                with open(RESULT_FILE, 'r') as f:
                    data = json.load(f)
                return jsonify(data)
        except Exception as e:
            return jsonify({"error": str(e)}), 500
            
    return jsonify({"error": "Unknown error"}), 500

if __name__ == '__main__':
    print("🚀 Dashboard running at http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
