from aiogram import Router, types, Bot
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, InlineQueryResultArticle, InputTextMessageContent
from app.utils.id_generator import generate_unique_id
from app.db.crud import add_message
from datetime import datetime
import logging

router = Router()
logger = logging.getLogger(__name__)

@router.inline_query()
async def inline_query_handler(inline_query: types.InlineQuery):
    """
    Обрабатывает инлайн-запрос: отправляет сообщение с кнопкой проверки активности.
    ID для отчёта отправляется сразу после инлайн-запроса, чтобы работало везде.
    """
    user_id = inline_query.from_user.id
    unique_id = generate_unique_id()
    now = datetime.utcnow().isoformat()
    # Сохраняем сообщение в БД
    await add_message(unique_id, user_id, now)
    # Кнопка для проверки активности
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Проверить активность", callback_data=f"checkin:{unique_id}")]
        ]
    )
    result = InlineQueryResultArticle(
        id=unique_id,
        title="Проверка активности",
        input_message_content=InputTextMessageContent(
            message_text="Пожалуйста, отметьте свою активность!"
        ),
        reply_markup=keyboard
    )
    await inline_query.answer([result], cache_time=0)
    logger.info(f"Инлайн-запрос от пользователя {user_id}, сгенерирован ID: {unique_id}")
    # Отправляем автору уникальный ID в личку сразу (работает всегда)
    await inline_query.bot.send_message(
        user_id,
        f"Ваш уникальный ID для отчёта (используйте только если вы отправили сообщение в чат):\n<code>{unique_id}</code>",
        parse_mode="HTML"
    ) 