# Telegram Check-in Bot

Бот для проверки активности пользователей канала через инлайн-режим.

## Быстрый старт

1. Скопируйте `.env.example` в `.env` и укажите токен бота.
2. Запустите через Docker Compose:
   ```bash
   docker-compose up --build
   ```
   Или локально:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   python -m app.main
   ```

## Использование

- Введите в Telegram: `@<ваш_бот> <любой текст>` в чате/канале.
- Отправьте сообщение с кнопкой "Проверить активность".
- Пользователи отмечают активность через кнопку.
- Автор получает уникальный ID для отчёта в личку.
- Отправьте этот ID боту в личные сообщения — получите CSV-файл с активностью.
- /pela отправляет ***** пела гея

## Переменные окружения
- `BOT_TOKEN` — токен Telegram-бота
- `DATABASE_PATH` — путь к базе данных SQLite

## Минимальные зависимости
- Python 3.10+
- aiogram
- aiosqlite
- python-dotenv

## Контакты
Для доработок и поддержки — обращайтесь к автору. 
SBU DRAKE - CORPORATION