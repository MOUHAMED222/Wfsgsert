import httpx
import math
import time

async def verify_token(token):
    url = f"https://api.telegram.org/bot{token}/getMe"
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url)
            if response.status_code == 200:
                data = response.json()
                if data.get("ok"):
                    return data["result"]
            return None
        except Exception:
            return None

def get_progress_bar(current, total):
    percentage = current * 100 / total
    finished_blocks = int(percentage / 10)
    unfinished_blocks = 10 - finished_blocks
    bar = "✅" * finished_blocks + "⬜" * unfinished_blocks
    return f"{bar} {percentage:.2f}%"

async def progress_callback(current, total, message, text):
    # Update every 10% or at the end to avoid flood limits
    if not hasattr(progress_callback, "last_update"):
        progress_callback.last_update = 0
    
    now = time.time()
    if now - progress_callback.last_update < 3 and current < total:
        return

    progress_callback.last_update = now
    bar = get_progress_bar(current, total)
    try:
        await message.edit_text(f"{text}\n\n{bar}")
    except Exception:
        pass
