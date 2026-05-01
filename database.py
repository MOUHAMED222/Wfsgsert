import sqlite3
import base64
from cryptography.fernet import Fernet
from config import DB_NAME, ENCRYPTION_KEY

# Simple encryption setup
def get_cipher():
    # Ensure key is 32 bytes and base64 encoded
    key = base64.urlsafe_b64encode(ENCRYPTION_KEY.ljust(32)[:32].encode())
    return Fernet(key)

cipher = get_cipher()

def encrypt_token(token):
    return cipher.encrypt(token.encode()).decode()

def decrypt_token(encrypted_token):
    return cipher.decrypt(encrypted_token.encode()).decode()

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Table for users
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            is_sudo INTEGER DEFAULT 0,
            language TEXT DEFAULT 'ar'
        )
    ''')
    
    # Table for scraped tokens
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            bot_username TEXT,
            encrypted_token TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def add_user(user_id, is_sudo=0):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('INSERT OR IGNORE INTO users (user_id, is_sudo) VALUES (?, ?)', (user_id, is_sudo))
    conn.commit()
    conn.close()

def is_sudo(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT is_sudo FROM users WHERE user_id = ?', (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result and result[0] == 1

def save_token(user_id, bot_username, token):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    encrypted = encrypt_token(token)
    cursor.execute('INSERT INTO tokens (user_id, bot_username, encrypted_token) VALUES (?, ?, ?)', 
                   (user_id, bot_username, encrypted))
    conn.commit()
    conn.close()

def get_user_lang(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT language FROM users WHERE user_id = ?', (user_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else 'ar'

def set_user_lang(user_id, lang):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET language = ? WHERE user_id = ?', (lang, user_id))
    conn.commit()
    conn.close()

# Initialize on import
init_db()
