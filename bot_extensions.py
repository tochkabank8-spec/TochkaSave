"""
🎨 ПРИМЕРЫ РАСШИРЕНИЯ ФУНКЦИОНАЛА БОТА
"""

# ════════════════════════════════════════════
# 1️⃣ БОТ С КНОПКАМИ (БОЛЕЕ УДОБНЫЙ)
# ════════════════════════════════════════════

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

async def start_with_buttons(update, context):
    """Главное меню с кнопками"""
    keyboard = [
        [
            InlineKeyboardButton("🎬 Видео 720p", callback_data="video_hd"),
            InlineKeyboardButton("📱 Видео 480p", callback_data="video_mobile"),
        ],
        [
            InlineKeyboardButton("🎵 Аудио MP3", callback_data="audio_mp3"),
            InlineKeyboardButton("📸 Фото", callback_data="photo"),
        ],
        [InlineKeyboardButton("ℹ️ Справка", callback_data="help")],
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "🎬 Выбери тип скачивания:\n\n"
        "Потом просто отправь ссылку",
        reply_markup=reply_markup
    )


# ════════════════════════════════════════════
# 2️⃣ СТАТИСТИКА И ЛОГИРОВАНИЕ
# ════════════════════════════════════════════

import json
from datetime import datetime

class BotStats:
    """Отслеживание статистики"""
    
    def __init__(self, stats_file="bot_stats.json"):
        self.stats_file = stats_file
        self.load_stats()
    
    def load_stats(self):
        """Загружает статистику из файла"""
        try:
            with open(self.stats_file, 'r') as f:
                self.stats = json.load(f)
        except:
            self.stats = {
                "total_downloads": 0,
                "youtube": 0,
                "tiktok": 0,
                "instagram": 0,
                "twitter": 0,
                "other": 0,
                "users": {}
            }
    
    def save_stats(self):
        """Сохраняет статистику в файл"""
        with open(self.stats_file, 'w') as f:
            json.dump(self.stats, f, indent=2)
    
    def record_download(self, url, user_id):
        """Записывает загрузку"""
        self.stats["total_downloads"] += 1
        
        # Определяем источник
        if "youtube" in url:
            self.stats["youtube"] += 1
        elif "tiktok" in url:
            self.stats["tiktok"] += 1
        elif "instagram" in url:
            self.stats["instagram"] += 1
        elif "twitter" in url or "x.com" in url:
            self.stats["twitter"] += 1
        else:
            self.stats["other"] += 1
        
        # Записываем пользователя
        if user_id not in self.stats["users"]:
            self.stats["users"][user_id] = 0
        self.stats["users"][user_id] += 1
        
        self.save_stats()
    
    def get_stats(self):
        """Получает красивую статистику"""
        total = self.stats["total_downloads"]
        return f"""
📊 СТАТИСТИКА:
━━━━━━━━━━━━━━━━━━━━━━━━
📥 Всего загрузок: {total}
🎬 YouTube: {self.stats['youtube']}
📱 TikTok: {self.stats['tiktok']}
📸 Instagram: {self.stats['instagram']}
🐦 Twitter: {self.stats['twitter']}
🔗 Другое: {self.stats['other']}
👥 Пользователей: {len(self.stats['users'])}
        """

# Использование:
stats = BotStats()

async def handle_download_with_stats(update, context):
    """Скачивание с записью статистики"""
    url = update.message.text
    # ... код скачивания ...
    stats.record_download(url, update.effective_user.id)


# ════════════════════════════════════════════
# 3️⃣ КЭШИРОВАНИЕ РЕЗУЛЬТАТОВ
# ════════════════════════════════════════════

import hashlib
import os

class DownloadCache:
    """Кэширует скачанные файлы"""
    
    def __init__(self, cache_dir="cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
    
    def get_cache_key(self, url):
        """Генерирует ключ кэша из URL"""
        return hashlib.md5(url.encode()).hexdigest()
    
    def get_cached(self, url):
        """Получает файл из кэша"""
        key = self.get_cache_key(url)
        cache_path = os.path.join(self.cache_dir, key)
        
        if os.path.exists(cache_path):
            return cache_path
        return None
    
    def save_to_cache(self, url, file_path):
        """Сохраняет файл в кэш"""
        key = self.get_cache_key(url)
        cache_path = os.path.join(self.cache_dir, key)
        
        # Копируем файл в кэш
        import shutil
        shutil.copy2(file_path, cache_path)
        return cache_path


# ════════════════════════════════════════════
# 4️⃣ БОТ С ОГРАНИЧЕНИЕМ ДОСТУПА
# ════════════════════════════════════════════

from functools import wraps

ALLOWED_USERS = [123456789, 987654321]  # ID разрешённых пользователей

def restricted(func):
    """Декоратор для ограничения доступа"""
    @wraps(func)
    async def wrapped(update, context, *args, **kwargs):
        user_id = update.effective_user.id
        
        if user_id not in ALLOWED_USERS:
            await update.message.reply_text(
                "❌ У вас нет доступа к этому боту"
            )
            return
        
        return await func(update, context, *args, **kwargs)
    return wrapped

@restricted
async def restricted_download(update, context):
    """Только для разрешённых пользователей"""
    # ... код ...
    pass


# ════════════════════════════════════════════
# 5️⃣ АСИНХРОННЫЙ ОЧЕРЕДЬ ЗАГРУЗОК
# ════════════════════════════════════════════

import asyncio
from collections import deque

class DownloadQueue:
    """Очередь для обработки загрузок по одной"""
    
    def __init__(self, max_concurrent=2):
        self.queue = deque()
        self.max_concurrent = max_concurrent
        self.active = 0
    
    async def add(self, url, user_id, callback):
        """Добавляет в очередь"""
        self.queue.append((url, user_id, callback))
        await self.process()
    
    async def process(self):
        """Обрабатывает очередь"""
        while self.queue and self.active < self.max_concurrent:
            url, user_id, callback = self.queue.popleft()
            self.active += 1
            
            try:
                await callback(url, user_id)
            finally:
                self.active -= 1


# ════════════════════════════════════════════
# 6️⃣ ПОДДЕРЖКА НЕСКОЛЬКИХ ЯЗЫКОВ
# ════════════════════════════════════════════

TRANSLATIONS = {
    "en": {
        "start": "Welcome to Download Bot!",
        "help": "Send me any link and I'll download it",
        "error": "Error occurred",
    },
    "ru": {
        "start": "Добро пожаловать в Download Bot!",
        "help": "Отправь мне ссылку и я скачаю контент",
        "error": "Произошла ошибка",
    }
}

def get_text(lang, key):
    """Получает текст на нужном языке"""
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, key)


# ════════════════════════════════════════════
# 7️⃣ ПРОГРЕСС СКАЧИВАНИЯ
# ════════════════════════════════════════════

import time

def download_progress_hook(d):
    """Хук для отслеживания прогресса"""
    if d['status'] == 'downloading':
        percent = d['_percent_str']
        speed = d['_speed_str']
        eta = d['_eta_str']
        print(f"⏳ {percent} at {speed} ETA {eta}")
    
    elif d['status'] == 'finished':
        print(f"✅ Скачивание завершено")

# Использование:
ydl_opts = {
    'progress_hooks': [download_progress_hook],
}


# ════════════════════════════════════════════
# 8️⃣ ИНЛАЙН КНОПКИ КАЛЬКУЛЯТОР
# ════════════════════════════════════════════

async def callback_handler(update, context):
    """Обработчик callback запросов от кнопок"""
    query = update.callback_query
    await query.answer()
    
    if query.data == "video_hd":
        await query.edit_message_text("🎬 Отправь ссылку на видео")
    
    elif query.data == "audio_mp3":
        await query.edit_message_text("🎵 Отправь ссылку для аудио")


# ════════════════════════════════════════════
# 9️⃣ СОХРАНЕНИЕ ИСТОРИИ ЗАГРУЗОК
# ════════════════════════════════════════════

import sqlite3

class DownloadHistory:
    """Сохраняет историю загрузок в БД"""
    
    def __init__(self, db_file="downloads.db"):
        self.db_file = db_file
        self.init_db()
    
    def init_db(self):
        """Инициализирует БД"""
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        c.execute('''CREATE TABLE IF NOT EXISTS downloads
                    (id INTEGER PRIMARY KEY,
                     user_id INTEGER,
                     url TEXT,
                     timestamp DATETIME,
                     status TEXT)''')
        conn.commit()
        conn.close()
    
    def add_download(self, user_id, url, status="pending"):
        """Добавляет запись о загрузке"""
        conn = sqlite3.connect(self.db_file)
        c = conn.cursor()
        
        from datetime import datetime
        timestamp = datetime.now()
        
        c.execute('''INSERT INTO downloads (user_id, url, timestamp, status)
                    VALUES (?, ?, ?, ?)''',
                 (user_id, url, timestamp, status))
        conn.commit()
        conn.close()


# 🔟 ОТПРАВКА ФАЙЛА ПО ЧАСТЯМ
# ════════════════════════════════════════════

async def send_large_file_in_parts(update, context, file_path, chunk_size=50*1024*1024):
    """Отправляет большой файл по частям"""
    file_size = os.path.getsize(file_path)
    
    with open(file_path, 'rb') as f:
        part = 1
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            
            # Создаём временный файл для части
            temp_file = f"part_{part}.tmp"
            with open(temp_file, 'wb') as tmp:
                tmp.write(chunk)
            
            await update.message.reply_document(
                document=open(temp_file, 'rb'),
                caption=f"Часть {part} из {(file_size + chunk_size - 1) // chunk_size}"
            )
            
            os.remove(temp_file)
            part += 1
