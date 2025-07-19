import aiosqlite
from app.config import DATABASE_PATH

async def get_db():
    """
    Асинхронно возвращает подключение к базе данных SQLite.
    """
    return await aiosqlite.connect(DATABASE_PATH)

async def init_db():
    """
    Инициализация базы данных: создание таблиц, если их нет.
    """
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            unique_id TEXT NOT NULL UNIQUE,
            author_id INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );
        """)
        await db.execute("""
        CREATE TABLE IF NOT EXISTS checkins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message_unique_id TEXT NOT NULL,
            user_id INTEGER NOT NULL,
            full_name TEXT NOT NULL,
            checkin_date TEXT NOT NULL,
            UNIQUE(message_unique_id, user_id)
        );
        """)
        await db.commit() 