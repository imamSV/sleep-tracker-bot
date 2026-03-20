from aiogram import Router
from aiogram.types import Message
from datetime import datetime

from app.services.sleep_service import get_stats, get_history

router = Router()


@router.message(lambda m: m.text == "/stats")
async def stats_handler(message: Message):
    data = get_stats(message.from_user.id)

    if not data or data[0] == 0:
        await message.answer("Нет данных")
        return

    total, avg_quality, avg_hours = data

    await message.answer(
        f"📊 Статистика:\n"
        f"Записей: {total}\n"
        f"Качество: {avg_quality:.1f}/10\n"
        f"Сон: {avg_hours:.1f} ч"
    )


@router.message(lambda m: m.text == "/history")
async def history_handler(message: Message):
    records = get_history(message.from_user.id)

    if not records:
        await message.answer("История пуста")
        return

    text = "📝 Последние записи:\n\n"

    for i, (sleep, wake, quality) in enumerate(records, 1):
        sleep_dt = datetime.fromisoformat(sleep)
        wake_dt = datetime.fromisoformat(wake)

        hours = (wake_dt - sleep_dt).total_seconds() / 3600

        text += f"{i}. {sleep_dt.strftime('%d.%m')} — {hours:.1f}ч, {quality}/10\n"

    await message.answer(text)