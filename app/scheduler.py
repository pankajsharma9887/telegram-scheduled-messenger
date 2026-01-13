"""
Time scheduling utilities.
"""
import asyncio
from datetime import datetime
from app.config import TIMEZONE

async def wait_until_target_time(hour: int, minute: int) -> bool:
    """
    Suspends execution until the specified hour and minute.
    
    Returns False if the time has already passed today.
    """
    now = datetime.now(TIMEZONE)
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)

    if now >= target:
        return False

    await asyncio.sleep((target - now).total_seconds())
    return True
