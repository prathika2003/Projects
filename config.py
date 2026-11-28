"""
CivicSense AI - Application Configuration
Supports flexible environment variables with robust Windows/cross-platform path resolution.
"""

from pathlib import Path
import os

# Base directory: points to CivicSense_AI/ root
BASE_DIR = Path(__file__).resolve().parent

class Config:
    """Base application configuration."""
    SECRET_KEY = os.environ.get("SECRET_KEY", "civicsense-ai-secret-key-development")
    
    # Path configurations
    DATA_DIR = BASE_DIR / "data"
    MODELS_DIR = BASE_DIR / "models"
    INSTANCE_DIR = BASE_DIR / "instance"
    
    # Database
    DATABASE_PATH = INSTANCE_DIR / "civicsense.db"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATABASE_PATH.as_posix()}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload settings
    UPLOAD_FOLDER = DATA_DIR / "uploads"
    COMPLAINT_IMAGES_FOLDER = DATA_DIR / "complaint_images"
    ALLOWED_EXTENSIONS = {"csv"}
    ALLOWED_IMAGE_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}
    MAX_CONTENT_LENGTH = 32 * 1024 * 1024  # 32 MB max upload limit
    
    # Default dataset path
    DEFAULT_DATASET = DATA_DIR / "bengaluru_civic_complaints_synthetic_sample.csv"
    PROCESSED_DATASET = DATA_DIR / "processed_active_dataset.csv"
    DATASET_METADATA_PATH = DATA_DIR / "active_dataset_metadata.json"
    
    # Default model artifact paths
    CLASSIFIER_MODEL_PATH = MODELS_DIR / "bengaluru_category_model.joblib"
    TFIDF_VECTORIZER_PATH = MODELS_DIR / "tfidf_vectorizer.joblib"
    LABEL_ENCODER_PATH = MODELS_DIR / "label_encoder.joblib"
    MODEL_METRICS_PATH = MODELS_DIR / "bengaluru_nlp_model_metrics.json"

    # AI Explanation Service (Groq API)
    GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "").strip()
    GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")

class DevelopmentConfig(Config):
    """Development environment configuration."""
    DEBUG = True
    TESTING = False

class TestingConfig(Config):
    """Testing environment configuration."""
    DEBUG = True
    TESTING = True
    DATABASE_PATH = BASE_DIR / "instance" / "test_civicsense.db"
    UPLOAD_FOLDER = BASE_DIR / "data" / "test_uploads"
    COMPLAINT_IMAGES_FOLDER = BASE_DIR / "data" / "test_complaint_images"
    PROCESSED_DATASET = BASE_DIR / "data" / "test_processed_active.csv"
    DATASET_METADATA_PATH = BASE_DIR / "data" / "test_active_metadata.json"

class ProductionConfig(Config):
    """Production environment configuration."""
    DEBUG = False
    TESTING = False

# Configuration mapping
config_by_name = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}
