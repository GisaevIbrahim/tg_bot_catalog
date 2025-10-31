import asyncio
import logging
from aiogram import Bot, Dispatcher
from dir_router import router
from config import TOKEN
from database.models import create_table


async def main():
    logging.basicConfig(level=logging.INFO)
    create_table()
    bot = Bot(TOKEN)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
