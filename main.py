import asyncio
from app.telegram_client import telegram_client, find_target_chat
from app.scheduler import wait_until_target_time
from app.messages import MESSAGE_1

async def send_message_at_fixed_time():
    """
    Entry point.
    Logs in to Telegram and sends a message exactly at 9:45 AM local time.
    """
    await telegram_client.start()
    chat = await find_target_chat()

    should_send = await wait_until_target_time(hour=9, minute=45)
    if not should_send:
        print("Target time already passed.")
        await telegram_client.disconnect()
        return

    sent = await telegram_client.send_message(chat, MESSAGE_1)
    print("Message sent at:", sent.date)

    await telegram_client.disconnect()

if __name__ == "__main__":
    asyncio.run(send_message_at_fixed_time())
