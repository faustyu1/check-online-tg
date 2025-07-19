import aiosqlite
from app.db.models import Message, CheckIn
from app.config import DATABASE_PATH
from typing import Optional, List

async def add_message(unique_id: str, author_id: int, created_at: str):
    """
    Добавляет сообщение с уникальным ID.
    """
    async with aiosqlite.connect(DATABASE_PATH) as db:
        await db.execute(
            "INSERT INTO messages (unique_id, author_id, created_at) VALUES (?, ?, ?)",
            (unique_id, author_id, created_at)
        )
        await db.commit()

async def get_message_by_unique_id(unique_id: str) -> Optional[Message]:
    """
    Получает сообщение по уникальному ID.
    """
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT unique_id, author_id, created_at FROM messages WHERE unique_id = ?",
            (unique_id,)
        ) as cursor:
            row = await cursor.fetchone()
            if row:
                return Message(*row)
    return None

async def add_checkin(message_unique_id: str, user_id: int, full_name: str, checkin_date: str) -> bool:
    """
    Добавляет отметку активности пользователя. Возвращает True, если новая, False если уже была.
    """
    async with aiosqlite.connect(DATABASE_PATH) as db:
        try:
            await db.execute(
                "INSERT INTO checkins (message_unique_id, user_id, full_name, checkin_date) VALUES (?, ?, ?, ?)",
                (message_unique_id, user_id, full_name, checkin_date)
            )
            await db.commit()
            return True
        except aiosqlite.IntegrityError:
            return False

async def get_checkins_by_message_id(message_unique_id: str) -> List[CheckIn]:
    """
    Получает список всех отметившихся пользователей по уникальному ID сообщения.
    """
    async with aiosqlite.connect(DATABASE_PATH) as db:
        async with db.execute(
            "SELECT message_unique_id, user_id, full_name, checkin_date FROM checkins WHERE message_unique_id = ?",
            (message_unique_id,)
        ) as cursor:
            rows = await cursor.fetchall()
            return [CheckIn(*row) for row in rows] 