from aiogram import Router
from aiogram.types import Message
from app.services.sleep_service import register_user

router = Router()


@router.message(lambda m: m.text == "/start")
async def start_handler(message: Message):
    user_id = message.from_user.id
    name = message.from_user.first_name

    register_user(user_id, name)

    await message.answer(
        f"Привет, {name}!\n\n"
        "Команды:\n"
        "/sleep — начать сон\n"
        "/wake — закончить сон\n"
        "/stats — статистика\n"
        "/history — история"
    )