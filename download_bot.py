"""
🎬 TELEGRAM BOT ДЛЯ СКАЧИВАНИЯ КОНТЕНТА
Поддерживает: Instagram, TikTok, YouTube, Twitter, Facebook и многое другое
"""

import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import yt_dlp
import os
from pathlib import Path
import asyncio

# ════════════════════════════════════════════
# 🔑 КОНФИГУРАЦИЯ
# ════════════════════════════════════════════

BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"  # Получи от @BotFather
DOWNLOAD_DIR = "downloads"
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50 MB

# Создаём папку для загрузок
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)


# ════════════════════════════════════════════
# 🛠️ ФУНКЦИИ СКАЧИВАНИЯ
# ════════════════════════════════════════════

def download_video(url: str) -> dict:
    """
    Скачивает видео/аудио со ссылки
    Возвращает: {"success": bool, "file": str, "error": str}
    """
    try:
        ydl_opts = {
            'format': 'best[ext=mp4]/best',
            'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
            'quiet': False,
            'no_warnings': False,
            'socket_timeout': 30,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"📥 Скачивание: {url}")
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)
            
            # Проверяем размер файла
            file_size = os.path.getsize(filename)
            if file_size > MAX_FILE_SIZE:
                os.remove(filename)
                return {
                    "success": False,
                    "file": None,
                    "error": f"❌ Файл слишком большой ({file_size / 1024 / 1024:.1f} MB > 50 MB)"
                }
            
            return {
                "success": True,
                "file": filename,
                "title": info.get('title', 'Video'),
                "size": file_size,
                "error": None
            }
    
    except Exception as e:
        return {
            "success": False,
            "file": None,
            "error": f"❌ Ошибка: {str(e)[:100]}"
        }


def download_audio(url: str) -> dict:
    """
    Скачивает аудио (MP3) со ссылки
    """
    try:
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
            'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
            'quiet': False,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"🎵 Скачивание аудио: {url}")
            info = ydl.extract_info(url, download=True)
            
            # Получаем имя файла MP3
            base_filename = ydl.prepare_filename(info)
            filename = base_filename.rsplit('.', 1)[0] + '.mp3'
            
            if os.path.exists(filename):
                return {
                    "success": True,
                    "file": filename,
                    "title": info.get('title', 'Audio'),
                    "error": None
                }
        
        return {
            "success": False,
            "file": None,
            "error": "❌ Не удалось преобразовать в MP3"
        }
    
    except Exception as e:
        return {
            "success": False,
            "file": None,
            "error": f"❌ Ошибка: {str(e)[:100]}"
        }


def get_supported_sites():
    """Получает список поддерживаемых сайтов"""
    sites = {
        "🎬 YouTube": "youtube.com, youtu.be",
        "📱 TikTok": "tiktok.com, vm.tiktok.com",
        "📸 Instagram": "instagram.com, ig.me",
        "🐦 Twitter/X": "twitter.com, x.com",
        "👍 Facebook": "facebook.com, fb.com",
        "🎥 Twitch": "twitch.tv",
        "👊 Reddit": "reddit.com",
        "🎵 SoundCloud": "soundcloud.com",
        "📹 Vimeo": "vimeo.com",
        "🔗 И ещё 1000+ сайтов": "yt-dlp поддерживает почти все"
    }
    return sites


# ════════════════════════════════════════════
# 🤖 ОБРАБОТЧИКИ БОТА
# ════════════════════════════════════════════

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /start"""
    keyboard = [
        [InlineKeyboardButton("📖 Справка", callback_data="help")],
        [InlineKeyboardButton("🔗 Поддерживаемые сайты", callback_data="sites")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    message = """
╔════════════════════════════════════╗
║  🎬 DOWNLOAD BOT 🎬               ║
║                                    ║
║  Скачивай видео, аудио и фото     ║
║  с любых сайтов!                  ║
╚════════════════════════════════════╝

✨ Просто отправь ссылку и я скачаю контент

Команды:
/start - Главное меню
/help - Справка
/sites - Поддерживаемые сайты
/video - Скачать видео (720p)
/audio - Скачать только аудио
"""
    await update.message.reply_text(message, reply_markup=reply_markup)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /help"""
    help_text = """
📖 КАК ИСПОЛЬЗОВАТЬ БОТ?

1️⃣ Отправь ссылку на видео:
   • Просто скопируй ссылку и отправь боту
   • Или используй команды ниже

2️⃣ Команды:
   /video - Скачать видео в хорошем качестве
   /audio - Скачать только аудио (MP3)

3️⃣ Примеры ссылок:
   🎬 https://www.youtube.com/watch?v=dQw4w9WgXcQ
   📱 https://vm.tiktok.com/ZM8bJ4YHQ/
   📸 https://instagram.com/p/ABC123def/
   🐦 https://twitter.com/user/status/123456

⚙️ ОПЦИИ:

Видео:
  • Автоматически выбирает лучшее качество
  • Максимум 50 MB (ограничение Telegram)
  • Скачивает за пару секунд

Аудио:
  • Преобразует в MP3 320 kbps
  • Подходит для музыки
  • Экономит место

⚠️ ВАЖНО:
  • Уважай авторские права
  • Некоторые сайты имеют ограничения
  • Не все видео можно скачать

❓ ПРОБЛЕМЫ?
  • Ссылка не работает → попробуй скопировать заново
  • Ошибка "слишком большой" → видео больше 50 MB
  • Видео защищено → сайт запретил скачивание
"""
    await update.message.reply_text(help_text)


async def sites_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /sites"""
    sites = get_supported_sites()
    message = "🌐 ПОДДЕРЖИВАЕМЫЕ САЙТЫ:\n\n"
    
    for emoji_name, url in sites.items():
        message += f"{emoji_name}\n{url}\n\n"
    
    message += "💡 Yt-dlp поддерживает 1000+ видеохостингов!\n"
    message += "Если нужен сайт — напиши в поддержку @SupportBot"
    
    await update.message.reply_text(message)


async def handle_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка отправки ссылки"""
    url = update.message.text.strip()
    
    # Проверяем, это ли ссылка
    if not url.startswith('http'):
        await update.message.reply_text("❌ Отправь корректную ссылку (начинай с http)")
        return
    
    # Отправляем статус загрузки
    status_msg = await update.message.reply_text("⏳ Скачиваю контент... это может занять пару секунд")
    
    try:
        # Скачиваем видео
        result = await asyncio.to_thread(download_video, url)
        
        if result["success"]:
            file_path = result["file"]
            
            # Отправляем видео
            with open(file_path, 'rb') as video_file:
                await update.message.reply_video(
                    video=video_file,
                    caption=f"✅ {result['title']}\n📦 {result['size'] / 1024 / 1024:.1f} MB"
                )
            
            # Удаляем временный файл
            os.remove(file_path)
            
            # Удаляем статус сообщение
            await status_msg.delete()
        
        else:
            await status_msg.edit_text(result["error"])
    
    except Exception as e:
        await status_msg.edit_text(f"❌ Ошибка: {str(e)[:100]}")


async def video_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /video"""
    await update.message.reply_text(
        "🎬 Отправь ссылку на видео (YouTube, TikTok, Instagram и т.д.)\n\n"
        "Примеры:\n"
        "• https://youtu.be/dQw4w9WgXcQ\n"
        "• https://vm.tiktok.com/ZM8bJ4YHQ/\n"
        "• https://instagram.com/p/ABC123/"
    )


async def audio_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Команда /audio"""
    url = update.message.text.split(maxsplit=1)
    
    if len(url) < 2:
        await update.message.reply_text(
            "🎵 Использование: /audio [ссылка]\n\n"
            "Или просто отправь ссылку, я её обработаю как видео"
        )
        return
    
    url = url[1]
    status_msg = await update.message.reply_text("⏳ Преобразую в MP3...")
    
    try:
        result = await asyncio.to_thread(download_audio, url)
        
        if result["success"]:
            with open(result["file"], 'rb') as audio_file:
                await update.message.reply_audio(
                    audio=audio_file,
                    title=result["title"]
                )
            os.remove(result["file"])
            await status_msg.delete()
        else:
            await status_msg.edit_text(result["error"])
    
    except Exception as e:
        await status_msg.edit_text(f"❌ Ошибка: {str(e)[:100]}")


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработка ошибок"""
    logger.error(f"Update {update} caused error {context.error}")


# ════════════════════════════════════════════
# 🚀 ЗАПУСК БОТА
# ════════════════════════════════════════════

def main():
    """Главная функция"""
    print("🤖 Запуск бота...")
    
    # Создаём приложение
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Добавляем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("sites", sites_command))
    application.add_handler(CommandHandler("video", video_command))
    application.add_handler(CommandHandler("audio", audio_command))
    
    # Обработчик любого текста (ссылки)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_url))
    
    # Обработчик ошибок
    application.add_error_handler(error_handler)
    
    print("✅ Бот запущен! Нажми Ctrl+C для остановки")
    
    # Запускаем бота
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
