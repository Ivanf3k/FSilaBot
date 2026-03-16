"""
Полезные гайды и статьи с внешними ссылками (Inline-кнопки)
"""
from aiogram import types
from aiogram.dispatcher import FSMContext
from app.keyboards.builders import main_menu
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

async def send_guides(message: types.Message, state: FSMContext):
    """Показать меню гайдов с Inline-кнопками"""
    await state.finish()

    text = """*📚 ГАЙДЫ И ПОЛЕЗНЫЕ МАТЕРИАЛЫ*

В данном разделе вы можете найти гайды по питанию/тренировкам и другие полезные материалы.

*Нажмите на кнопку ниже, чтобы открыть статью:*"""

    # Создаем Inline-клавиатуру с кнопками-ссылками
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("📈 Массонабор", url="https://telegra.ph/Hh-06-01-10"),
        InlineKeyboardButton("⚖️ Рекомпозиция", url="https://telegra.ph/Rekompoziciya-sushka-12-09")
    )

    keyboard.add(
        InlineKeyboardButton("📊 Прогресс", url="https://telegra.ph/Progress---ehto-ne-skuchno-s-07-09"),
        InlineKeyboardButton("🩹 Травмы", url="https://telegra.ph/Testovyj-dokument-07-09")
    )

    keyboard.add(
        InlineKeyboardButton("💊 Спортпит", url="https://telegra.ph/Sport-pit-07-09")
    )

    await message.answer(text, reply_markup=keyboard, parse_mode='Markdown')

def register_handlers(dp):
    """Регистрация обработчиков"""
    # Сообщения
    dp.register_message_handler(send_guides, commands=['guides'], state="*")
    dp.register_message_handler(send_guides, lambda m: m.text == "📚 Гайды", state="*")