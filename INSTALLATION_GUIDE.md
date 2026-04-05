═══════════════════════════════════════════════════════════════
  ПОЛНАЯ ИНСТРУКЦИЯ ПО РАЗВЁРТЫВАНИЮ DOWNLOAD BOT
═══════════════════════════════════════════════════════════════

📋 СОДЕРЖАНИЕ:
1. Требования
2. Установка зависимостей
3. Получение Bot Token
4. Запуск локально
5. Развёртывание на сервер (Railway, Heroku)
6. Тестирование
7. Решение проблем


═══════════════════════════════════════════════════════════════
1️⃣ ТРЕБОВАНИЯ
═══════════════════════════════════════════════════════════════

✅ Python 3.8+
✅ Интернет соединение
✅ Аккаунт в Telegram
✅ FFmpeg (для конвертации аудио)

Проверь версию Python:
   python3 --version

Проверь FFmpeg:
   ffmpeg -version


═══════════════════════════════════════════════════════════════
2️⃣ УСТАНОВКА ЗАВИСИМОСТЕЙ
═══════════════════════════════════════════════════════════════

📦 Установи необходимые библиотеки:

   pip install python-telegram-bot
   pip install yt-dlp
   pip install python-dotenv

или из requirements.txt:

   pip install -r requirements.txt


⚙️ УСТАНОВКА FFmpeg:

🔵 На Windows:
   1. Скачай с https://ffmpeg.org/download.html
   2. Распаковай в папку (например C:\ffmpeg)
   3. Добавь в PATH:
      - Открой "Параметры системы" → "Переменные среды"
      - Добавь C:\ffmpeg\bin в PATH

🟢 На Linux/Mac:
   # Linux (Ubuntu/Debian)
   sudo apt install ffmpeg

   # Mac
   brew install ffmpeg


═══════════════════════════════════════════════════════════════
3️⃣ ПОЛУЧЕНИЕ BOT TOKEN
═══════════════════════════════════════════════════════════════

🤖 ШАГИ:

1. Открой Telegram и найди @BotFather
   https://t.me/BotFather

2. Напиши: /start

3. Следуй инструкциям:
   /newbot

4. Введи имя бота:
   • Должно заканчиваться на "bot"
   • Например: "MyDownloadBot"

5. Введи username:
   • Должен быть уникален
   • Например: @my_download_bot

6. 🎉 Получишь токен:
   Пример: 123456789:ABCDEfghIjklmnopQrStUvwXyZ

7. Скопируй токен и сохрани его!


═══════════════════════════════════════════════════════════════
4️⃣ ЗАПУСК ЛОКАЛЬНО (на своём компьютере)
═══════════════════════════════════════════════════════════════

🔧 СПОСОБ 1: Быстрый старт

1. Замени BOT_TOKEN в download_bot.py:

   BOT_TOKEN = "123456789:ABCDEfghIjklmnopQrStUvwXyZ"

2. Запусти:

   python download_bot.py

3. Открой Telegram и напиши своему боту

4. Отправь ссылку на видео и жди результата


🔧 СПОСОБ 2: Использование .env файла (безопаснее)

1. Создай файл .env:

   BOT_TOKEN=123456789:ABCDEfghIjklmnopQrStUvwXyZ

2. Обнови код download_bot.py:

   from dotenv import load_dotenv
   load_dotenv()
   BOT_TOKEN = os.getenv("BOT_TOKEN")

3. Запусти:

   python download_bot.py

⚠️ ВАЖНО: Никогда не публикуй .env в GitHub!


═══════════════════════════════════════════════════════════════
5️⃣ РАЗВЁРТЫВАНИЕ НА СЕРВЕР (Railway)
═══════════════════════════════════════════════════════════════

📱 Railway.app — бесплатный хостинг для ботов!

🔴 ШАГИ:

1. Зарегистрируйся: https://railway.app
   (Можешь использовать GitHub аккаунт)

2. Создай новый проект:
   • Нажми "New Project"
   • Выбери "Deploy from GitHub"

3. Подключи свой GitHub репозиторий:
   • Авторизуйся через GitHub
   • Выбери репозиторий с ботом

4. Добавь переменные окружения:
   • Variables
   • Добавь BOT_TOKEN со своим токеном

5. Создай Procfile в корне проекта:

   worker: python download_bot.py

6. Создай requirements.txt:

   python-telegram-bot==20.0
   yt-dlp==2023.12.30
   python-dotenv==1.0.0

7. Deploy и готово! ✅


═══════════════════════════════════════════════════════════════
6️⃣ РАЗВЁРТЫВАНИЕ НА HEROKU
═══════════════════════════════════════════════════════════════

⚠️ Heroku стал платным, но есть альтернативы.
Рекомендуем Railway или Render.


═══════════════════════════════════════════════════════════════
7️⃣ УЛУЧШЕННЫЙ БОТ С КНОПКАМИ
═══════════════════════════════════════════════════════════════

🎯 Добавь кнопки быстрого доступа:

from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_menu_keyboard():
    keyboard = [
        [InlineKeyboardButton("🎬 Видео 720p", callback_data="video_720")],
        [InlineKeyboardButton("🎵 Аудио MP3", callback_data="audio_mp3")],
        [InlineKeyboardButton("📸 Фото", callback_data="photo")],
        [InlineKeyboardButton("ℹ️ Справка", callback_data="help")],
    ]
    return InlineKeyboardMarkup(keyboard)


═══════════════════════════════════════════════════════════════
8️⃣ ОПТИМИЗАЦИЯ ДЛЯ БОЛЬШИХ ФАЙЛОВ
═══════════════════════════════════════════════════════════════

📦 Проблема: Telegram ограничивает размер файла

Решение 1: Сжимай видео
   ydl_opts = {
       'format': 'worst[ext=mp4]',  # Самое худшее качество
       'postprocessors': [{
           'key': 'FFmpegVideoConvertor',
           'preferedformat': 'mp4'
       }]
   }

Решение 2: Отправляй по ссылке
   await update.message.reply_text(
       f"📥 Скачай здесь: {download_link}"
   )

Решение 3: Разбивай на части
   # Используй ffmpeg для разбиения видео


═══════════════════════════════════════════════════════════════
9️⃣ СТРУКТУРА ПРОЕКТА
═══════════════════════════════════════════════════════════════

download_bot/
├── download_bot.py        # Основной файл бота
├── requirements.txt       # Зависимости
├── Procfile              # Для развёртывания
├── .env                  # Переменные (не публикуй!)
├── .gitignore            # Исключить из Git
├── downloads/            # Папка для скачанных файлов
└── README.md             # Документация

.gitignore содержит:
   .env
   downloads/
   __pycache__/
   *.pyc


🔟 ТЕСТИРОВАНИЕ БОТА
═══════════════════════════════════════════════════════════════

✅ ТЕСТОВЫЕ ССЫЛКИ:

YouTube (короткое видео):
   https://youtu.be/9bZkp7q19f0

TikTok:
   https://vm.tiktok.com/ZM8bJ4YHQ/

Instagram (если рядом):
   https://instagram.com/p/ABC123/

Twitter:
   https://twitter.com/user/status/123456

SoundCloud (для аудио):
   https://soundcloud.com/artist/track


✅ ПРОВЕРКА:

1. Запусти бота
2. Отправь команду /start
3. Отправь тестовую ссылку
4. Жди результата (обычно 5-15 секунд)


1️⃣1️⃣ ЧАСТЫЕ ПРОБЛЕМЫ И РЕШЕНИЯ
═══════════════════════════════════════════════════════════════

❌ "ModuleNotFoundError: No module named 'yt_dlp'"
   ✅ pip install yt_dlp

❌ "FFmpeg not found"
   ✅ Установи FFmpeg (см. выше)

❌ "Bot token invalid"
   ✅ Проверь токен в BotFather

❌ "Timeout error"
   ✅ Видео скачивается долго, увеличь timeout

❌ "Видео слишком большой"
   ✅ Используй более низкое качество в ydl_opts

❌ "Ссылка не работает"
   ✅ Некоторые сайты блокируют yt-dlp
   ✅ Попробуй с другой ссылкой

❌ "Permission denied"
   ✅ Дай права на запись в папку downloads/


1️⃣2️⃣ ПРОДВИНУТЫЕ ВОЗМОЖНОСТИ
═══════════════════════════════════════════════════════════════

📊 ДОБАВЬ ЛОГИРОВАНИЕ:

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

💾 СОХРАНЕНИЕ ИСТОРИИ:

import json
history = {"downloads": []}
# Сохраняй каждую загрузку


📈 СТАТИСТИКА:

stats = {
    "total_downloads": 0,
    "youtube": 0,
    "tiktok": 0,
}

🔐 ОГРАНИЧЕНИЕ ДОСТУПА:

ADMIN_ID = 123456789

if update.effective_user.id != ADMIN_ID:
    await update.message.reply_text("❌ Доступ запрещён")
    return


1️⃣3️⃣ КОМАНДЫ БОТА
═══════════════════════════════════════════════════════════════

/start           - Главное меню
/help            - Справка
/sites           - Поддерживаемые сайты
/video [url]     - Скачать видео
/audio [url]     - Скачать аудио (MP3)
/stats           - Статистика (если добавишь)


1️⃣4️⃣ СОВЕТЫ ДЛЯ УСПЕХА
═══════════════════════════════════════════════════════════════

✅ БЕЗОПАСНОСТЬ:
   • Не публикуй BOT_TOKEN в GitHub
   • Используй .env файл
   • Проверяй входящие данные

✅ ОПТИМИЗАЦИЯ:
   • Кэшируй результаты
   • Используй asyncio для параллельных загрузок
   • Удаляй файлы после отправки

✅ УДОБСТВО:
   • Добавь кнопки (InlineKeyboardButton)
   • Показывай прогресс загрузки
   • Предусмотри обработку ошибок

✅ ОТЛАДКА:
   • Включи логирование
   • Используй print() для отладки
   • Проверяй лог файлы


═══════════════════════════════════════════════════════════════
  ✅ ГОТОВО! ТВОЙ БОТ ГОТОВ К ИСПОЛЬЗОВАНИЮ!
═══════════════════════════════════════════════════════════════

Если есть вопросы:
• Документация yt-dlp: https://github.com/yt-dlp/yt-dlp
• python-telegram-bot: https://python-telegram-bot.readthedocs.io
• Railway поддержка: https://railway.app/support
