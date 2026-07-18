import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default-dev-secret-key')
    FLASK_ENV = os.environ.get('FLASK_ENV', 'production')
    PORT = int(os.environ.get('PORT', 8000))
    DEBUG = FLASK_ENV == 'development'
