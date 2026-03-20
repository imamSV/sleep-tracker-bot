from aiogram import Router
from aiogram.types import Message
from app.services.sleep_service import start_sleep, end_sleep

router = Router()


@router.message(lambda m: m.text == "/sleep")
async def sleep_handler(message: Message):
    if not start_sleep(message.from_user.id):
        await message.answer("❌ Сон уже запущен")
        return

    await message.answer("😴 Сон начался")


@router.message(lambda m: m.text == "/wake")
async def wake_handler(message: Message):
    result = end_sleep(message.from_user.id)

    if not result:
        await message.answer("❌ Нет активного сна")
        return

    sleep_time, wake_time = result
    hours = (wake_time - sleep_time).total_seconds() / 3600

    await message.answer(
        f"⏰ Ты спал {hours:.1f} часов\nОцени от 1 до 10"
    )