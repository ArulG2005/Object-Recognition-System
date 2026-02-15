from ultralytics import YOLO
from flask import Flask, render_template, request, Response, jsonify, redirect, url_for, flash, session, send_from_directory
from waitress import serve
from PIL import Image
import cv2
import numpy as np
import json
import io
import base64
import os

from flask_pymongo import PyMongo
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize MongoDB
mongo = PyMongo(app)

# Initialize the YOLO model
print("[*] Loading YOLO model...")
model = YOLO(app.config['MODEL_PATH'])
print("[✓] Model loaded successfully!")

# Directory setup
ANNOTATED_DIR = Config.ANNOTATED_DIR
TRAINING_DATASET_DIR = Config.TRAINING_DATASET_DIR
UPLOAD_FOLDER = Config.UPLOAD_FOLDER
PROCESSED_VIDEO_FOLDER = Config.PROCESSED_VIDEO_FOLDER

os.makedirs(ANNOTATED_DIR, exist_ok=True)
os.makedirs(TRAINING_DATASET_DIR, exist_ok=True)
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_VIDEO_FOLDER, exist_ok=True)

# Global variable for webcam detection results
detected_boxes = []

# ─── Class Mapping ───────────────────────────────────────────────────────────
CLASS_MAPPING = {
    'airplane': 0, 'apple': 1, 'backpack': 2, 'banana': 3, 'baseball bat': 4,
    'baseball glove': 5, 'bear': 6, 'bed': 7, 'bench': 8, 'bicycle': 9,
    'bird': 10, 'boat': 11, 'book': 12, 'bottle': 13, 'bowl': 14,
    'broccoli': 15, 'bus': 16, 'cake': 17, 'car': 18, 'carrot': 19,
    'cat': 20, 'cell phone': 21, 'chair': 22, 'clock': 23, 'couch': 24,
    'cow': 25, 'cup': 26, 'dining table': 27, 'dog': 28, 'donut': 29,
    'elephant': 30, 'fire hydrant': 31, 'fork': 32, 'frisbee': 33,
    'giraffe': 34, 'handbag': 35, 'horse': 36, 'hot dog': 37,
    'keyboard': 38, 'kite': 39, 'knife': 40, 'laptop': 41, 'microwave': 42,
    'motorcycle': 43, 'mouse': 44, 'orange': 45, 'oven': 46,
    'parking meter': 47, 'person': 48, 'pizza': 49, 'potted plant': 50,
    'refrigerator': 51, 'remote': 52, 'sandwich': 53, 'scissors': 54,
    'sheep': 55, 'sink': 56, 'skateboard': 57, 'skis': 58, 'snowboard': 59,
    'spoon': 60, 'sports ball': 61, 'stop sign': 62, 'suitcase': 63,
    'surfboard': 64, 'teddy bear': 65, 'tennis racket': 66, 'tie': 67,
    'toilet': 68, 'toothbrush': 69, 'traffic light': 70, 'train': 71,
    'truck': 72, 'tv': 73, 'umbrella': 74, 'vase': 75, 'wine glass': 76,
    'zebra': 77
}


# ─── Page Routes ─────────────────────────────────────────────────────────────

@app.route('/')
def root():
    return render_template('landing.html')


@app.route('/about')
def about():
    return render_template('AboutUs.html')


@app.route('/contact')
def contact():
    return render_template('Contact.html')


@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            flash('Passwords do not match!', 'danger')
            return redirect(url_for('signup'))

        existing_user = mongo.db.users.find_one({
            '$or': [{'username': username}, {'email': email}]
        })
        if existing_user:
            flash('Username or Email already exists!', 'danger')
            return redirect(url_for('signup'))

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = {'username': username, 'email': email, 'password': hashed_password}
        mongo.db.users.insert_one(new_user)

        flash('Account created successfully!', 'success')
        return redirect(url_for('login'))

    return render_template('signup.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = mongo.db.users.find_one({'username': username})
        if user and check_password_hash(user['password'], password):
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('first'))
        else:
            flash('Invalid username or password!', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('username', None)
    flash('You have been logged out!', 'success')
    return redirect(url_for('login'))


@app.route('/first')
def first():
    return render_template('first.html')


@app.route('/train')
def train():
    return render_template('train.html')


@app.route('/detect')
def detect():
    return render_template('index.html')


# ─── Detection API Routes ───────────────────────────────────────────────────

@app.route('/detect_image', methods=['POST'])
def detect_image():
    if 'image_file' not in request.files:
        return jsonify({'error': 'No image file provided'}), 400

    try:
        image_file = request.files['image_file']
        image = Image.open(image_file.stream).convert('RGB')
        boxes, img_str = detect_objects_on_image(image)
        return jsonify({'boxes': boxes, 'image': img_str})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/annotate_images', methods=['POST'])
def annotate_images():
    if 'images' not in request.files:
        return jsonify({'error': 'No images provided'}), 400

    try:
        files = request.files.getlist('images')
        annotated_files = []

        for file in files:
            image = Image.open(file.stream).convert('RGB')
            boxes, img_str = detect_objects_on_image(image)

            annotated_image = Image.open(io.BytesIO(base64.b64decode(img_str)))
            annotated_path = os.path.join(ANNOTATED_DIR, file.filename)
            annotated_image.save(annotated_path)
            annotated_files.append(annotated_path)

            annotation_path = os.path.splitext(annotated_path)[0] + '.txt'
            with open(annotation_path, 'w') as ann_file:
                for box in boxes:
                    x1, y1, x2, y2, class_name, prob = box
                    width = x2 - x1
                    height = y2 - y1
                    x_center = (x1 + x2) / 2 / image.width
                    y_center = (y1 + y2) / 2 / image.height
                    norm_width = width / image.width
                    norm_height = height / image.height
                    class_id = get_class_id(class_name)
                    ann_file.write(f"{class_id} {x_center} {y_center} {norm_width} {norm_height}\n")

        return jsonify({'message': 'Annotation completed successfully', 'annotated_files': annotated_files})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/train_model', methods=['POST'])
def train_model():
    try:
        model.train(data=prepare_training_data(), epochs=5)
        return jsonify({'message': 'Training completed successfully!'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─── Webcam Routes ───────────────────────────────────────────────────────────

@app.route('/detect_webcam')
def detect_webcam():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/detect_webcam_results')
def detect_webcam_results():
    global detected_boxes
    return jsonify({'boxes': detected_boxes})


# ─── Video Route ─────────────────────────────────────────────────────────────

@app.route('/detect_video_frames', methods=['POST'])
def detect_video_frames():
    if 'video_file' not in request.files:
        return jsonify({'error': 'No file part'}), 400

    video_file = request.files['video_file']
    if video_file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    video_path = os.path.join(UPLOAD_FOLDER, video_file.filename)
    video_file.save(video_path)

    video = cv2.VideoCapture(video_path)
    frames = []
    all_detections = []
    frame_count = 0
    fps = video.get(cv2.CAP_PROP_FPS)

    while True:
        ret, frame = video.read()
        if not ret:
            break

        if frame_count % int(fps) == 0:
            results = model(frame)
            frame_detections = []
            for result in results:
                boxes = result.boxes.data.tolist()
                for box in boxes:
                    x1, y1, x2, y2, conf, cls = box
                    class_name = model.names[int(cls)]
                    frame_detections.append([x1, y1, x2, y2, class_name, conf])

            annotated_frame = results[0].plot()
            _, buffer = cv2.imencode('.jpg', annotated_frame)
            frame_base64 = base64.b64encode(buffer).decode('utf-8')

            frames.append(frame_base64)
            all_detections.append(frame_detections)

        frame_count += 1

    video.release()

    return jsonify({
        'message': 'Video processed successfully.',
        'frames': frames,
        'detections': all_detections
    })


@app.route('/static/processed_videos/<filename>')
def serve_processed_video(filename):
    return send_from_directory(PROCESSED_VIDEO_FOLDER, filename)


# ─── Helper Functions ────────────────────────────────────────────────────────

def detect_objects_on_image(image):
    """Run YOLO detection on a PIL Image, return bounding boxes and annotated base64 image."""
    results = model.predict(image)
    result = results[0]
    output = []

    image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)

    for box in result.boxes:
        x1, y1, x2, y2 = [round(x) for x in box.xyxy[0].tolist()]
        class_id = box.cls[0].item()
        prob = round(box.conf[0].item(), 2)
        class_name = result.names[class_id]

        cv2.rectangle(image_cv, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(image_cv, f"{class_name} {prob}", (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        output.append([x1, y1, x2, y2, class_name, prob])

    processed_image = Image.fromarray(cv2.cvtColor(image_cv, cv2.COLOR_BGR2RGB))
    buffered = io.BytesIO()
    processed_image.save(buffered, format='JPEG')
    img_str = base64.b64encode(buffered.getvalue()).decode()

    return output, img_str


def detect_objects_on_frame(frame):
    """Run YOLO detection on a video frame."""
    results = model.predict(frame)
    result = results[0]
    output = []
    for box in result.boxes:
        x1, y1, x2, y2 = [round(x) for x in box.xyxy[0].tolist()]
        class_id = box.cls[0].item()
        prob = round(box.conf[0].item(), 2)
        class_name = result.names[class_id]
        output.append([x1, y1, x2, y2, class_name, prob])
    return output, results


def gen_frames():
    """Generate webcam frames with YOLO detection overlay."""
    cap = cv2.VideoCapture(0)
    global detected_boxes

    while True:
        success, frame = cap.read()
        if not success:
            break

        boxes, results = detect_objects_on_frame(frame)
        detected_boxes = boxes

        for box in boxes:
            x1, y1, x2, y2, class_name, prob = box
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{class_name} {prob}", (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

    cap.release()


def get_class_id(class_name):
    """Map a class name to its integer ID."""
    if class_name in CLASS_MAPPING:
        return CLASS_MAPPING[class_name]
    else:
        print(f"Warning: '{class_name}' is not a recognized class name.")
        return None


def prepare_training_data():
    """Generate a YOLO-format dataset.yaml for training."""
    class_names = list(CLASS_MAPPING.keys())
    yaml_content = f"""
    train: {os.path.abspath(ANNOTATED_DIR)}
    val: {os.path.abspath(ANNOTATED_DIR)}
    nc: {len(class_names)}
    names: {json.dumps(class_names)}
    """

    yaml_file_path = os.path.join(TRAINING_DATASET_DIR, 'dataset.yaml')
    with open(yaml_file_path, 'w') as yaml_file:
        yaml_file.write(yaml_content)

    return yaml_file_path


# ─── Entry Point ─────────────────────────────────────────────────────────────

if __name__ == '__main__':
    print("\n" + "=" * 50)
    print("  Object Detection System is starting...")
    print("  Open http://localhost:5000 in your browser")
    print("  Press Ctrl+C to stop the server")
    print("=" * 50 + "\n")
    app.run(host='0.0.0.0', port=5000, debug=True)
