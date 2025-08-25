import os

class Config:
    # Secret key for sessions (change in real project)
    SECRET_KEY = os.environ.get("SECRET_KEY") or "bank123"

    # If you want to use SQLite (simple database)
    SQLALCHEMY_DATABASE_URI = "sqlite:///bank.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Debug mode (turn off in production)
    DEBUG = True
