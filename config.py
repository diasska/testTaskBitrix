import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')
BITRIX_WEBHOOK = os.getenv('BITTRIX_API_KEY')
MANAGER_CHAT_ID = os.getenv('MANAGER_ID')
USE_MOCK = os.getenv("USE_MOCK", "true").lower() == "true"
