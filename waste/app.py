from flask import Flask, render_template, request, jsonify
import base64
import re
import os
from PIL import Image
import torch
from torchvision import models, transforms
from collections import OrderedDict

app = Flask(__name__)

# ==== Load Model Once ====
model = models.resnet18()
num_classes = 2  # Your target classes
model.fc = torch.nn.Linear(model.fc.in_features, num_classes)

# Load the pre-trained model but ignore fc layer
state_dict = torch.load('e_waste_model.pth', map_location=torch.device('cpu'))
new_state_dict = OrderedDict()

for k, v in state_dict.items():
    if 'fc' not in k:  # Skip fc weights to avoid mismatch
        new_state_dict[k] = v

model.load_state_dict(new_state_dict, strict=False)
model.eval()

# ==== Transform Function ====
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

# ==== Serve HTML ====
@app.route('/')
def index():
    return render_template('open.html')

# ==== Receive Image and Predict ====
@app.route('/upload_image', methods=['POST'])
def upload_image():
    data = request.get_json()
    image_data = data['image']

    # Decode Base64
    image_data = re.sub('^data:image/.+;base64,', '', image_data)
    image_bytes = base64.b64decode(image_data)

    # Save Image Locally
    filename = 'static/e_waste_submission.png'
    os.makedirs('static', exist_ok=True)
    with open(filename, 'wb') as f:
        f.write(image_bytes)

    # ==== Prediction Part ====
    img = Image.open(filename).convert('RGB')
    img_t = transform(img).unsqueeze(0)

    with torch.no_grad():
        output = model(img_t)
        predicted = torch.argmax(output, 1).item()

    labels = {0: 'Non-defective', 1: 'Defective'}  # Your labels
    result = labels[predicted]

    # ==== Return Result ====
    return jsonify({'message': 'Image received and saved successfully!', 'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)
