from aiogram import Router
from aiogram.types import Message
from app.services.sleep_service import set_sleep_quality

router = Router()


@router.message(lambda m: m.text and m.text.isdigit() and 1 <= int(m.text) <= 10)
async def rating_handler(message: Message):
    rating = int(message.text)

    if set_sleep_quality(message.from_user.id, rating):
        await message.answer(f"✅ Оценка {rating} сохранена")
    else:
        await message.answer("❌ Нет записи для оценки")