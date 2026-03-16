"""
Основной файл бота
"""
import asyncio
import sys
import logging
from aiogram import Bot, Dispatcher
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.utils import executor

from app.config import Config
from app.handlers.guides import register_handlers as register_guides_handlers
from app.handlers.start import register_handlers as register_start_handlers
from app.handlers.profile import register_handlers as register_profile_handlers
from app.handlers.workout import register_handlers as register_workout_handlers
from app.handlers.nutrition import register_handlers as register_nutrition_handlers


# Фикс для Python 3.14
if sys.version_info >= (3, 14):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def create_bot():
    """Создание и настройка бота"""
    # Проверка конфигурации
    if not Config.validate():
        return None

    # Создаем event loop для Python 3.14
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

    # Инициализация бота
    bot = Bot(token=Config.BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(bot, storage=storage, loop=loop)

    # Регистрация ВСЕХ обработчиков
    register_start_handlers(dp)
    register_profile_handlers(dp)
    register_workout_handlers(dp)
    register_nutrition_handlers(dp)
    register_guides_handlers(dp)

    return dp, loop

async def on_startup(dp):
    """Действия при запуске"""
    logger.info("=" * 60)
    logger.info("🏋️‍♂️  ФОРМУЛА СИЛЫ БОТ ЗАПУЩЕН")
    logger.info("=" * 60)
    logger.info(f"Токен: {'✅ Установлен' if Config.BOT_TOKEN else '❌ Отсутствует'}")
    logger.info(f"Админы: {Config.ADMIN_IDS}")
    logger.info("=" * 60)

async def on_shutdown(dp):
    """Действия при остановке"""
    logger.info("Остановка бота...")
    await dp.storage.close()
    await dp.storage.wait_closed()

def start_bot():
    """Запуск бота"""
    result = create_bot()
    if not result:
        return

    dp, loop = result

    # Запуск
    executor.start_polling(
        dp,
        skip_updates=True,
        on_startup=on_startup,
        on_shutdown=on_shutdown,
        loop=loop
    )