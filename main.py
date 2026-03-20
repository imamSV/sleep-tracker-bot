import asyncio
import logging

from app.bot import bot, dp
from app.database.db import init_db

from app.handlers.common import router as common_router
from app.handlers.sleep import router as sleep_router
from app.handlers.stats import router as stats_router
from app.handlers.rating import router as rating_router


logging.basicConfig(level=logging.INFO)


async def main():
    init_db()

    dp.include_router(common_router)
    dp.include_router(sleep_router)
    dp.include_router(stats_router)
    dp.include_router(rating_router)

    logging.info("Bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())