<div align="center">

# 🔍 Object Recognition System

### AI-Powered Real-Time Object Detection using YOLOv8

[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-00FFFF?style=for-the-badge&logo=yolo&logoColor=black)](https://ultralytics.com)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)
[![MongoDB](https://img.shields.io/badge/MongoDB-6.0+-47A248?style=for-the-badge&logo=mongodb&logoColor=white)](https://mongodb.com)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

**Detect, annotate, and train object recognition models — all from your browser.**

[🚀 Get Started](#-quick-start) · [✨ Features](#-features) · [📖 Documentation](#-project-structure) · [🤝 Contributing](#-contributing)

---

</div>

## 📋 Table of Contents

- [About](#-about)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [Usage](#-usage-guide)
- [API Endpoints](#-api-endpoints)
- [Model Information](#-model-information)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🧠 About

The **Object Recognition System (ORS)** is a full-stack web application that brings the power of deep learning-based object detection to your browser. Built with **Flask** and **YOLOv8**, it enables users to detect objects in images, videos, and live webcam feeds — with support for **78+ object classes** including people, vehicles, animals, and everyday items.

Whether you're a student exploring computer vision, a developer prototyping detection pipelines, or a researcher annotating datasets — ORS provides an intuitive, beautiful interface to get the job done.

### 🎯 What Can It Do?

| Capability | Description |
|:---:|---|
| 🖼️ **Image Detection** | Upload any image and instantly detect all objects with bounding boxes and confidence scores |
| 🎬 **Video Analysis** | Process video files frame-by-frame with annotated detection results |
| 📷 **Live Webcam** | Real-time object detection streaming directly from your webcam |
| 🏷️ **Auto-Annotation** | Automatically generate YOLO-format annotation files for your images |
| 🔄 **Custom Training** | Train and fine-tune models on your own annotated datasets |

---

## ✨ Features

<div align="center">

| Feature | Details |
|---------|---------|
| 🔐 **User Authentication** | Secure signup/login system with password hashing (pbkdf2:sha256) |
| 🎨 **Modern UI** | Beautiful, responsive design with Bootstrap 5, animations, and glassmorphism |
| ⚡ **Real-Time Processing** | Live webcam feed with sub-second detection latency |
| 📊 **Detection Results** | Interactive results table with class names and confidence percentages |
| 🗄️ **MongoDB Backend** | Persistent user data storage with Flask-PyMongo |
| 📱 **Responsive Design** | Works seamlessly on desktop, tablet, and mobile devices |
| 🛡️ **Session Management** | Secure session-based authentication with Flask sessions |

</div>

---

## 🛠️ Tech Stack

<div align="center">

| Layer | Technology |
|:-----:|:----------:|
| **Frontend** | HTML5 · Bootstrap 5 · CSS3 · JavaScript |
| **Backend** | Python · Flask · Waitress |
| **AI / ML** | YOLOv8 (Ultralytics) · PyTorch · OpenCV |
| **Database** | MongoDB · Flask-PyMongo |
| **Security** | Werkzeug · Flask-Bcrypt · Flask-Login |
| **Image Processing** | Pillow · NumPy · OpenCV |

</div>

---

## 📁 Project Structure

```
Object-Recognition-System/
│
├── 📄 app.py                    # Main Flask application
├── ⚙️ config.py                  # Configuration settings
├── 📋 requirements.txt           # Python dependencies
├── 📖 README.md                  # Project documentation
├── 🚫 .gitignore                 # Git ignore rules
│
├── 📂 templates/                 # Jinja2 HTML templates
│   ├── landing.html              #   Landing page
│   ├── login.html                #   User login
│   ├── signup.html               #   User registration
│   ├── first.html                #   Home dashboard
│   ├── index.html                #   Detection interface
│   ├── train.html                #   Training interface
│   ├── AboutUs.html              #   About page
│   └── Contact.html              #   Contact page
│
├── 📂 static/                    # Static assets (images, CSS, JS)
│   ├── ods_logo.png              #   Application logo
│   ├── train_nobg.gif            #   Training icon
│   ├── detect_nobg.gif           #   Detection icon
│   └── landing_page_graphics2.png #  Landing illustration
│
├── 📂 models/                    # YOLO model weights
│   └── best.pt                   #   YOLOv8 model file
│
├── 📂 uploads/                   # Uploaded video files
├── 📂 annotated_images/          # Auto-annotated outputs
└── 📂 training_dataset/          # Training data & YAML configs
```

---

## 🚀 Quick Start

### Prerequisites

| Requirement | Version |
|:-----------:|:-------:|
| Python | 3.10+ |
| MongoDB | 6.0+ |
| pip | Latest |

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ArulG2005/Object-Recognition-System.git
cd Object-Recognition-System
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Download the YOLO Model

Download a pretrained YOLOv8 model and place it in the `models/` directory:

```bash
# Option 1: YOLOv8 Nano (6 MB - Fastest)
# Download from: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8n.pt

# Option 2: YOLOv8 Small (22 MB - Balanced)
# Download from: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8s.pt

# Option 3: YOLOv8 Medium (50 MB - Most Accurate)
# Download from: https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8m.pt
```

**Rename** the downloaded file to `best.pt` and place it in `models/`:

```
models/best.pt
```

> **PowerShell (Windows):**
> ```powershell
> Invoke-WebRequest -Uri "https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8n.pt" -OutFile "models\best.pt"
> ```

### 4️⃣ Start MongoDB

```bash
mongod
```

### 5️⃣ Run the Application

```bash
python app.py
```

You should see:

```
[*] Loading YOLO model...
[✓] Model loaded successfully!

==================================================
  Object Detection System is starting...
  Open http://localhost:5000 in your browser
  Press Ctrl+C to stop the server
==================================================
```

🎉 **Open [http://localhost:5000](http://localhost:5000) in your browser!**

---

## 📖 Usage Guide

### 🔐 Authentication Flow

1. Visit the **Landing Page** → Click **"Get Started"**
2. **Sign Up** with a username, email, and password
3. **Log In** to access the detection dashboard

### 🖼️ Image Detection

1. Navigate to **Detect** from the home dashboard
2. Click **"Upload Image"** and select an image file
3. View the annotated image with bounding boxes and the results table

### 🎬 Video Detection

1. Click **"Upload Video"** and select a video file
2. The system processes frames and displays detections with a progress bar
3. Browse through annotated frames with detection results

### 📷 Live Webcam Detection

1. Click **"Live Camera"** to start real-time detection
2. Objects are detected and highlighted in the live feed
3. Click **"Stop Camera"** to end the session

### 🏷️ Auto-Annotation & Training

1. Go to the **Train** page from the home dashboard
2. Upload images for automatic YOLO-format annotation
3. Start model training with your annotated dataset

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `GET` | `/` | Landing page |
| `GET` | `/login` | Login page |
| `POST` | `/login` | Authenticate user |
| `GET` | `/signup` | Registration page |
| `POST` | `/signup` | Create new account |
| `GET` | `/logout` | End user session |
| `GET` | `/first` | Home dashboard |
| `GET` | `/detect` | Detection interface |
| `GET` | `/train` | Training interface |
| `GET` | `/about` | About page |
| `GET` | `/contact` | Contact page |
| `POST` | `/detect_image` | Detect objects in uploaded image |
| `POST` | `/detect_video_frames` | Process video for detection |
| `GET` | `/detect_webcam` | Live webcam detection stream |
| `GET` | `/detect_webcam_results` | Get latest webcam detections |
| `POST` | `/annotate_images` | Auto-annotate uploaded images |
| `POST` | `/train_model` | Train model on annotated data |

---

## 🤖 Model Information

### Supported Object Classes (78 Classes)

The system detects objects from the **COCO dataset**, including:

<details>
<summary>📋 Click to expand full class list</summary>

| ID | Class | ID | Class | ID | Class |
|:--:|-------|:--:|-------|:--:|-------|
| 0 | Airplane | 26 | Cup | 52 | Remote |
| 1 | Apple | 27 | Dining Table | 53 | Sandwich |
| 2 | Backpack | 28 | Dog | 54 | Scissors |
| 3 | Banana | 29 | Donut | 55 | Sheep |
| 4 | Baseball Bat | 30 | Elephant | 56 | Sink |
| 5 | Baseball Glove | 31 | Fire Hydrant | 57 | Skateboard |
| 6 | Bear | 32 | Fork | 58 | Skis |
| 7 | Bed | 33 | Frisbee | 59 | Snowboard |
| 8 | Bench | 34 | Giraffe | 60 | Spoon |
| 9 | Bicycle | 35 | Handbag | 61 | Sports Ball |
| 10 | Bird | 36 | Horse | 62 | Stop Sign |
| 11 | Boat | 37 | Hot Dog | 63 | Suitcase |
| 12 | Book | 38 | Keyboard | 64 | Surfboard |
| 13 | Bottle | 39 | Kite | 65 | Teddy Bear |
| 14 | Bowl | 40 | Knife | 66 | Tennis Racket |
| 15 | Broccoli | 41 | Laptop | 67 | Tie |
| 16 | Bus | 42 | Microwave | 68 | Toilet |
| 17 | Cake | 43 | Motorcycle | 69 | Toothbrush |
| 18 | Car | 44 | Mouse | 70 | Traffic Light |
| 19 | Carrot | 45 | Orange | 71 | Train |
| 20 | Cat | 46 | Oven | 72 | Truck |
| 21 | Cell Phone | 47 | Parking Meter | 73 | TV |
| 22 | Chair | 48 | Person | 74 | Umbrella |
| 23 | Clock | 49 | Pizza | 75 | Vase |
| 24 | Couch | 50 | Potted Plant | 76 | Wine Glass |
| 25 | Cow | 51 | Refrigerator | 77 | Zebra |

</details>

### Model Options

| Model | Size | mAP<sup>val</sup> | Speed (CPU) | Best For |
|-------|:----:|:--:|:------:|----------|
| YOLOv8n | 6 MB | 37.3 | ⚡ Fast | Quick prototyping, low-resource devices |
| YOLOv8s | 22 MB | 44.9 | 🔄 Medium | Balanced speed and accuracy |
| YOLOv8m | 50 MB | 50.2 | 🎯 Slower | High accuracy requirements |

---

## ⚙️ Configuration

All settings are centralized in [`config.py`](config.py):

| Setting | Default | Environment Variable |
|---------|---------|---------------------|
| Secret Key | `Object-recognition-System` | `SECRET_KEY` |
| MongoDB URI | `mongodb://localhost:27017/ORS` | `MONGO_URI` |
| Model Path | `models/best.pt` | `MODEL_PATH` |

Override any setting via environment variables:

```bash
# Example: Use a different MongoDB instance
export MONGO_URI="mongodb://user:pass@remote-host:27017/ORS"
python app.py
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Commit** your changes
   ```bash
   git commit -m "Add amazing feature"
   ```
4. **Push** to your branch
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open** a Pull Request

### 💡 Ideas for Contributions

- [ ] Add support for more YOLO model variants
- [ ] Implement object tracking across video frames
- [ ] Add export functionality (CSV, JSON, PDF reports)
- [ ] Docker containerization
- [ ] User-uploaded custom model support
- [ ] Detection history and analytics dashboard

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 📬 Contact

Have questions or suggestions? Reach out!

<div align="center">

[![Email](https://img.shields.io/badge/Email-mailtogarul%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:mailtogarul@gmail.com)
[![GitHub](https://img.shields.io/badge/GitHub-ArulG2005-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ArulG2005)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-arul2005-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/arul2005)

</div>

---

<div align="center">

**⭐ If you found this project helpful, please give it a star! ⭐**

Made with ❤️ by [Arul G](https://github.com/ArulG2005)

</div>
```
