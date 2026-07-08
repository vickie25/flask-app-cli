import os

class Config:
    DEBUG = True
    SECRET_KEY = os.getenv("SECRET_KEY", "development-secret-key")