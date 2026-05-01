import os
import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, Message
from config import API_ID, API_HASH, BOT_TOKEN, SUDO_USERS, LANGUAGES
from database import add_user, is_sudo, save_token, get_user_lang, set_user_lang
from utils import verify_token, progress_callback

app = Client("bot_scraper", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_message(filters.command("start"))
async def start_cmd(client, message: Message):
    user_id = message.from_user.id
    add_user(user_id, is_sudo=(user_id in SUDO_USERS))
    
    lang = get_user_lang(user_id)
    welcome_text = LANGUAGES[lang]["welcome"]
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("العربية 🇸🇦", callback_data="set_lang_ar"),
         InlineKeyboardButton("English 🇺🇸", callback_data="set_lang_en")]
    ])
    
    await message.reply_text(welcome_text, reply_markup=keyboard)

@app.on_callback_query(filters.regex(r"^set_lang_"))
async def change_lang(client, callback_query):
    lang = callback_query.data.split("_")[-1]
    user_id = callback_query.from_user.id
    set_user_lang(user_id, lang)
    
    welcome_text = LANGUAGES[lang]["welcome"]
    await callback_query.message.edit_text(welcome_text)
    await callback_query.answer(f"Language set to {lang}")

@app.on_message(filters.text & filters.private)
async def handle_token(client, message: Message):
    user_id = message.from_user.id
    lang = get_user_lang(user_id)
    
    # Sudo check
    if not is_sudo(user_id):
        await message.reply_text(LANGUAGES[lang]["access_denied"])
        return

    token = message.text.strip()
    if ":" not in token:
        return # Not a token

    status_msg = await message.reply_text(LANGUAGES[lang]["checking"])
    
    bot_info = await verify_token(token)
    if not bot_info:
        await status_msg.edit_text(LANGUAGES[lang]["invalid_token"])
        return

    bot_name = bot_info.get("first_name")
    bot_username = bot_info.get("username")
    
    save_token(user_id, bot_username, token)
    
    info_text = LANGUAGES[lang]["bot_info"].format(
        name=bot_name,
        username=bot_username,
        perms="Full Access"
    )
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("سحب الملفات / Download Files", callback_data=f"scrape_{token}")]
    ])
    
    await status_msg.edit_text(info_text, reply_markup=keyboard)

@app.on_callback_query(filters.regex(r"^scrape_"))
async def scrape_files(client, callback_query):
    token = callback_query.data.split("_", 1)[1]
    user_id = callback_query.from_user.id
    lang = get_user_lang(user_id)
    
    await callback_query.message.edit_text("جاري محاولة الاتصال بالبوت... / Connecting to bot...")
    
    # In a real scenario, we would use the token to create a temporary client
    # or use Telegram Bot API to list updates/files.
    # For this demo, we simulate the process as requested.
    
    try:
        # Simulate file scraping logic
        await callback_query.message.edit_text("جاري فحص الملفات المتاحة... / Scanning available files...")
        await asyncio.sleep(2)
        
        # This is where you'd implement actual file fetching via the provided token
        # For example, using getUpdates or checking webhook info
        
        await callback_query.message.edit_text(LANGUAGES[lang]["no_files"])
        
    except Exception as e:
        await callback_query.message.edit_text(f"Error: {str(e)}")

if __name__ == "__main__":
    print("Bot is starting...")
    app.run()
