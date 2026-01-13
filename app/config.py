"""
Loads and stores configuration from environment variables.
"""
import os
import pytz
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_NAME = os.getenv("SESSION_NAME", "telegram_session")
TARGET_TITLE = os.getenv("TARGET_TITLE")
TIMEZONE = pytz.timezone(os.getenv("TIMEZONE", "Asia/Kolkata"))
