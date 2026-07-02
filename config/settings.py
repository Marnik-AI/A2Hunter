from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
DEBUG = os.getenv("DEBUG") == "True"

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

SCAN_INTERVAL = int(os.getenv("SCAN_INTERVAL"))

LOG_LEVEL = os.getenv("LOG_LEVEL")

AVITO_URL = os.getenv("AVITO_URL")

AVITO_SEARCH_URL = os.getenv("AVITO_SEARCH_URL")