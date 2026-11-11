import asyncio
from aiogram import Bot, Dispatcher

from config import API_BOT
from app.handlers import router

async def main():
    bot =  Bot(token=API_BOT)
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())