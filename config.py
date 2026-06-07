import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "change-me")
DB_PATH = os.path.join(os.path.dirname(__file__), "magneticpulse.db")
