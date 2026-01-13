import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from config import load_config
from database.db import DataBase
from handlers.user_handlers.hopper import check_funnel_progress
from services.yookassa import check_payment_status

logging.basicConfig(
    level=logging.WARNING,  # Общий уровень логирования (для всех логгеров)
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

# Устанавливаем уровень логирования для aiogram в INFO (или DEBUG)
logging.getLogger("aiogram").setLevel(logging.INFO)
scheduler = AsyncIOScheduler()



async def main():
    config = load_config()
    bot = Bot(token=config.tg_bot.token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    dp["config"] = config
    dp["db"] = DataBase()
    dp["dp"] = dp

    scheduler.add_job(
        check_funnel_progress,
        "interval",
        days=1,
        args=[bot, DataBase()]
    )

    scheduler.add_job(
        check_payment_status,
        "interval",
        seconds=10,
        args=[bot, DataBase()]
    )

    scheduler.start()

    #import StartHandler
    from handlers.start_handlers import router as start_handlers

    #Import AdminHandlers
    from handlers.admin_handlers.admin_handlers import router as admin_handlers
    from handlers.admin_handlers.utm_handlers import router as utm_handlers
    from handlers.admin_handlers.peoples_handlers import router as peopless_handlers
    from  handlers.admin_handlers.broadcast_handlers import router as broadcast_handlers

    dp.include_router(admin_handlers)
    dp.include_router(utm_handlers)
    dp.include_router(peopless_handlers)
    dp.include_router(broadcast_handlers)

    from handlers.user_handlers.user_handlers import router as user_handlers
    from handlers.user_handlers.review_handlers import router as review_handlers
    from handlers.user_handlers.friends_handlers import router as friends_handlers
    from handlers.user_handlers.social_handlers import router as social_handlers
    from handlers.user_handlers.materials_handlers import router as materials_handlers
    from handlers.user_handlers.about_me_handlers import router as about_me_handlers
    from handlers.user_handlers.hopper import router as hopper_handlers
    from handlers.user_handlers.services import router as services_handlers

    dp.include_router(start_handlers)

    dp.include_router(user_handlers)
    dp.include_router(review_handlers)
    dp.include_router(friends_handlers)
    dp.include_router(social_handlers)
    dp.include_router(materials_handlers)
    dp.include_router(about_me_handlers)
    dp.include_router(hopper_handlers)
    dp.include_router(services_handlers)

    try:
        await bot.delete_webhook()
        await dp.start_polling(bot)
    except Exception as e:
        logging.error(f"Ошибка при запуске бота: {e}")
        await bot.close()


if __name__ == "__main__":
    asyncio.run(main())
