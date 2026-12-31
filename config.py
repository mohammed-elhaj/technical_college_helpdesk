import os
import secrets

class Config:
    # Set SECRET_KEY in the environment; the random fallback signs users out on restart
    SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///helpdesk.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.path.join('static', 'uploads')
    # Demo admin account created on first run
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL', 'admin@college.edu')
    ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'admin123')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
