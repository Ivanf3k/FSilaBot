from aiogram import types
from aiogram.dispatcher import FSMContext
from app.keyboards.builders import main_menu


async def send_welcome(message: types.Message, state: FSMContext):
    """Обработчик /start"""
    await state.finish()

    text = """🏋️‍♂️ *Формула Силы - твой персональный фитнес-наставник!*

Я помогу тебе:
✅ Создать идеальную программу тренировок
✅ Рассчитать питание под твои цели
✅ Научиться правильной технике
✅ Достичь максимальных результатов

*С чего начать?*
1. Пройди анкету (кнопка ниже)
2. Получи индивидуальные рекомендации
3. Выбери тип тренировок
4. Начни действовать!

*Помни:* Сила - это не только вес на штанге, это дисциплина, питание и восстановление! 💪"""

    await message.answer(text, reply_markup=main_menu(), parse_mode='Markdown')


async def send_about(message: types.Message, state: FSMContext):
    """Информация о боте"""
    await state.finish()

    text = """*ℹ️ О боте "Формула Силы"*

*📊 Техническая информация:*
• Версия: 1.0
• Разработчик: @sila60kg
• Дата запуска: 01.02.2026

*🌟 Возможности:*
• Индивидуальные программы тренировок
• Расчет питания по формулам
• Выбор типа тренировок (бодибилдинг/пауэрлифтинг)
• Полезные гайды и советы

*📞 Поддержка и обратная связь:*
По всем вопросам и предложениям:
@sila60kg

*💡 Советы по использованию:*
• Регулярно обновляй профиль при изменении веса
• Сочетай тренировки с правильным питанием
• Слушай свое тело и не пропускай восстановление
• Отслеживай прогресс и корректируй программу

*Формула Силы = Тренировки + Питание + Восстановление* 🏋️‍♂️🥗💤"""

    await message.answer(text, reply_markup=main_menu(), parse_mode='Markdown')


def register_handlers(dp):
    """Регистрация обработчиков"""
    dp.register_message_handler(send_welcome, commands=['start'], state="*")
    dp.register_message_handler(send_about, commands=['about'], state="*")
    dp.register_message_handler(send_about, lambda m: m.text == "ℹ️ О боте", state="*")
    dp.register_message_handler(send_welcome, lambda m: m.text in ["🔙 Назад", "В главное меню"], state="*")