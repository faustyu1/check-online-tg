from aiogram import Router, types
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
from app.db.crud import get_message_by_unique_id, get_checkins_by_message_id
import csv
import os

router = Router()

@router.message(Command("start"))
async def start_command(message: Message):
    """
    Обрабатывает команду /start и рассказывает, что это за бот. Только в личке.
    """
    if message.chat.type != "private":
        return
    text = (
        "👋 Я бот для проверки активности пользователей в Telegram-каналах!\n\n"
    )
    await message.answer(text)

@router.message(Command("pela"))
async def pela_command(message: Message):
    """
    Обрабатывает команду /pela и отправляет фиксированный текст. Работает везде.
    """
    await message.answer("пела гей гея пела")

@router.message()
async def private_message_handler(message: Message):
    """
    Обрабатывает личные сообщения: если сообщение содержит уникальный ID, проверяет авторство и отправляет CSV-файл. Только в личке.
    """
    if message.chat.type != "private":
        return
    if not message.text or len(message.text.strip()) < 5:
        return
    unique_id = message.text.strip()
    msg = await get_message_by_unique_id(unique_id)
    if not msg:
        await message.answer("ID не найден. Проверьте правильность ввода.")
        return
    if msg.author_id != message.from_user.id:
        await message.answer("У вас нет доступа к этому отчету.")
        return
    checkins = await get_checkins_by_message_id(unique_id)
    if not checkins:
        await message.answer("Нет данных по активности.")
        return
    # Генерируем CSV-файл
    filename = f"checkins_{unique_id}.csv"
    with open(filename, "w", newline='', encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["userId", "fullName", "checkInDate"])
        for c in checkins:
            writer.writerow([c.user_id, c.full_name, c.checkin_date])
    await message.answer_document(FSInputFile(filename))
    os.remove(filename) 