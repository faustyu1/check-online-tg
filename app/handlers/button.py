from aiogram import Router, types
from aiogram.types import CallbackQuery
from app.db.crud import add_checkin
from datetime import datetime

router = Router()

@router.callback_query(lambda c: c.data.startswith("checkin:"))
async def checkin_handler(callback_query: CallbackQuery):
    """
    Обрабатывает нажатие на кнопку проверки активности.
    """
    user = callback_query.from_user
    unique_id = callback_query.data.split(":", 1)[1]
    now = datetime.utcnow().isoformat()
    # Пытаемся добавить отметку активности
    is_new = await add_checkin(unique_id, user.id, user.full_name or user.username or str(user.id), now)
    if is_new:
        text = "Спасибо! Ваша активность засчитана."
    else:
        text = "Ваша активность уже была засчитана ранее."
    await callback_query.answer(text, show_alert=True) 