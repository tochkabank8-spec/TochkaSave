# Download Bot 🎬

Telegram бот для скачивания видео, аудио и фото со ссылок с любых сайтов.

**Поддерживает**: YouTube, TikTok, Instagram, Twitter/X, Facebook, Twitch, Reddit, SoundCloud и ещё 1000+ видеохостингов!

## ✨ Особенности

- ✅ Скачивает видео в хорошем качестве
- ✅ Конвертирует в MP3 (аудио)
- ✅ Работает за пару секунд
- ✅ Простой и удобный интерфейс
- ✅ Легко развернуть на сервер

## 🚀 Быстрый старт

### 1. Получи токен бота

Открой Telegram и найди [@BotFather](https://t.me/BotFather):
- Напиши `/newbot`
- Введи имя бота (например: "My Download Bot")
- Введи username (например: @my_download_bot)
- Скопируй полученный токен

### 2. Установи зависимости

```bash
pip install -r requirements.txt
```

Также установи FFmpeg:
- **Windows**: https://ffmpeg.org/download.html
- **Mac**: `brew install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`

### 3. Настрой бота

Открой `download_bot.py` и замени:
```python
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
```

На свой токен:
```python
BOT_TOKEN = "123456789:ABCDEfghIjklmnopQrStUvwXyZ"
```

### 4. Запусти бота

```bash
python download_bot.py
```

### 5. Тестируй!

- Открой Telegram
- Найди своего бота (@my_download_bot)
- Напиши `/start`
- Отправь ссылку на видео
- Получи видео в ответ! 📥

## 📋 Команды

- `/start` - Главное меню
- `/help` - Справка и примеры
- `/sites` - Список поддерживаемых сайтов
- `/video [url]` - Скачать видео
- `/audio [url]` - Скачать аудио (MP3)

## 🔗 Примеры ссылок для тестирования

```
🎬 YouTube: https://youtu.be/9bZkp7q19f0
📱 TikTok: https://vm.tiktok.com/ZM8bJ4YHQ/
📸 Instagram: https://instagram.com/p/ABC123/
🐦 Twitter: https://twitter.com/user/status/123456
```

## 📚 Требования

- Python 3.8+
- FFmpeg (для конвертации аудио)
- Интернет соединение

## 🌐 Развёртывание на сервер

### Railway (рекомендуется)

1. Залей проект на GitHub
2. Перейди на [railway.app](https://railway.app)
3. Нажми "New Project" → "Deploy from GitHub"
4. Выбери свой репозиторий
5. Добавь переменную `BOT_TOKEN`
6. Deploy!

Бот будет работать 24/7! 🚀

## 📚 Документация

- [QUICK_START.md](QUICK_START.md) - Быстрый старт за 5 минут
- [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) - Полная инструкция
- [bot_extensions.py](bot_extensions.py) - Примеры расширения функционала

## 🛠️ Расширение функционала

В файле `bot_extensions.py` есть примеры:
- Добавления кнопок
- Статистики загрузок
- Кэширования результатов
- Ограничения доступа
- И ещё много полезного!

## ⚠️ Важно

- **Уважай авторские права** - скачивай только свой контент
- **Не используй для спама** - это может привести к бану аккаунта
- **Некоторые сайты блокируют** скачивание по их правилам

## 🐛 Проблемы и решения

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "FFmpeg not found"
Установи FFmpeg (см. раздел выше)

### "Bot token invalid"
Проверь токен в @BotFather

### "Файл слишком большой"
Видео больше 50 MB - ограничение Telegram

## 🤝 Помощь и поддержка

Если что-то не работает:
1. Прочитай документацию в папке
2. Проверь логи ошибок
3. Попробуй другую ссылку
4. Создай Issue на GitHub

## 📄 Лицензия

MIT License - используй как угодно!

## 👨‍💻 Автор

Created with ❤️ by [Your Username](https://github.com/your-username)

## ⭐ Понравился проект?

Поставь звёзду! ⭐

---

**Версия**: 1.0.0  
**Последнее обновление**: 2024
