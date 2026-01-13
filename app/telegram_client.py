"""
Telegram client initialization and chat discovery logic.
"""
from telethon import TelegramClient
from app.config import API_ID, API_HASH, SESSION_NAME, TARGET_TITLE

telegram_client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

async def find_target_chat():
    """
    Searches dialogs and returns the Telegram entity
    matching TARGET_TITLE.
    """
    async for dialog in telegram_client.iter_dialogs():
        if dialog.name == TARGET_TITLE:
            return dialog.entity
    raise RuntimeError("Target chat not found")
