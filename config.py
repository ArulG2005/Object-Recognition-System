import os

class Config:
    """Flask application configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'Object-recognition-System')
    MONGO_URI = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/ORS')
    
    # Model configuration
    MODEL_PATH = os.environ.get('MODEL_PATH', os.path.join('models', 'best.pt'))
    
    # Directory paths
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    ANNOTATED_DIR = os.path.join(BASE_DIR, 'annotated_images')
    TRAINING_DATASET_DIR = os.path.join(BASE_DIR, 'training_dataset')
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    PROCESSED_VIDEO_FOLDER = os.path.join(BASE_DIR, 'static', 'processed_videos')
