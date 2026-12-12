import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from asaxiy.config import Settings
from asaxiy.database import make_engine
from .main import build_router


async def main() -> None:
    secret = Settings().bot_token
    if secret is None or not secret.get_secret_value():
        raise RuntimeError("BOT_TOKEN .env ichida yo‘q")

    engine = make_engine()
    dispatcher = Dispatcher(storage=MemoryStorage())
    dispatcher.include_router(build_router(engine))

    try:
        async with Bot(token=secret.get_secret_value()) as bot:
            await dispatcher.start_polling(bot, handle_as_tasks=False)
    finally:
        engine.dispose()


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())