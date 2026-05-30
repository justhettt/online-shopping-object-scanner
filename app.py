import os
from flask import Flask, request, jsonify, render_template
from ultralytics import YOLO
import cv2

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# CHANGE: Using the Medium model (yolov8m) for much higher accuracy
# The first run will download 'yolov8m.pt' (~50MB)
model = YOLO('yolov8m.pt') 

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect_object():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file:
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        # CHANGE: We add a 'conf' parameter here to filter out low-quality detections
        # Objects with less than 50% confidence won't even be processed
        results = model(filepath, conf=0.5)

        best_confidence = 0
        best_label = ""

        for r in results:
            boxes = r.boxes
            for box in boxes:
                conf = float(box.conf[0])
                if conf > best_confidence:
                    best_confidence = conf
                    class_id = int(box.cls[0])
                    best_label = model.names[class_id]

        os.remove(filepath)

        if best_label:
            # IMPROVEMENT: Add keywords to the search to get better shopping results
            # We search for "Buy [Object] Online" to trigger shopping cards better
            query = f"buy {best_label} online"
            shopping_url = f"https://www.google.com/search?tbm=shop&q={query}"
            
            return jsonify({
                'object': best_label.replace('_', ' ').capitalize(), 
                'confidence': round(best_confidence * 100, 2), 
                'url': shopping_url
            })
        else:
            return jsonify({'error': 'Object not recognized with high enough confidence. Please try a clearer photo.'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)