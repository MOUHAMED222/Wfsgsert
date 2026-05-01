import os

# Telegram API Credentials
API_ID = int(os.getenv("API_ID", "1234567"))  # Replace with your API ID
API_HASH = os.getenv("API_HASH", "your_api_hash")  # Replace with your API Hash
BOT_TOKEN = os.getenv("BOT_TOKEN", "your_bot_token")  # Replace with your Bot Token

# Sudo Users (Admin IDs)
SUDO_USERS = [123456789]  # Replace with your Telegram User ID

# Database Configuration
DB_NAME = "bot_scraper.db"

# Encryption Key (for sensitive tokens)
ENCRYPTION_KEY = os.getenv("ENCRYPTION_KEY", "very_secret_key_32_chars_long_!!")

# Languages
LANGUAGES = {
    "ar": {
        "welcome": "أهلاً بك في بوت سحب ملفات البوتات. أرسل توكن البوت للبدء.",
        "invalid_token": "التوكن غير صحيح، يرجى التأكد منه.",
        "checking": "جاري التحقق من التوكن...",
        "bot_info": "معلومات البوت:\nالاسم: {name}\nالمعرف: @{username}\nالصلاحيات: {perms}",
        "access_denied": "عذراً، ليس لديك صلاحية لاستخدام هذا البوت.",
        "progress": "جاري التحميل: {percent}%",
        "files_found": "تم العثور على {count} ملفات.",
        "no_files": "لم يتم العثور على ملفات مرتبطة بهذا التوكن."
    },
    "en": {
        "welcome": "Welcome to Bot Files Scraper. Send a bot token to start.",
        "invalid_token": "Invalid token, please check it.",
        "checking": "Checking token...",
        "bot_info": "Bot Info:\nName: {name}\nUsername: @{username}\nPermissions: {perms}",
        "access_denied": "Sorry, you don't have permission to use this bot.",
        "progress": "Downloading: {percent}%",
        "files_found": "Found {count} files.",
        "no_files": "No files found associated with this token."
    }
}
