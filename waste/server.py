from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
from PIL import Image
from io import BytesIO
import random
import os

app = Flask(__name__)
CORS(app)  # Enable CORS to connect with frontend

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload_image', methods=['POST'])
def upload_image():
    data = request.json
    image_data = data.get('image')

    # Remove 'data:image/png;base64,' part
    image_base64 = image_data.split(',')[1]

    # Decode and save image
    image = Image.open(BytesIO(base64.b64decode(image_base64)))
    filename = f"{UPLOAD_FOLDER}/ewaste_{random.randint(1000,9999)}.png"
    image.save(filename)

    print(f"Image saved as {filename}")

    # Mock Eco-Points awarding logic (replace with ML model later if desired)
    eco_points_awarded = random.choice([10, 20, 30, 50])

    return jsonify({"status": "success", "points": eco_points_awarded})

if __name__ == '__main__':
    app.run(debug=True)
