import os

from dotenv import load_dotenv

# Secrets live in a git-ignored .env file at the project root (see .env.example).
load_dotenv()


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', "sqlite:///site.db")
    UPLOAD_FOLDER = 'uploads'
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
