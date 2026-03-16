"""
Обработчики для питания
"""
from aiogram import types
from aiogram.dispatcher import FSMContext
from app.keyboards.builders import main_menu
from app.services.calculator import UserDataStorage
from app.services.nutritionist import AdaptiveNutritionist

async def send_nutrition_plan(message: types.Message, state: FSMContext):
    """План питания"""
    await state.finish()

    # Получаем данные пользователя
    user_data = UserDataStorage.get_profile(message.from_user.id)

    if not user_data:
        # Если профиль не заполнен
        text = """*🥗 ПЛАН ПИТАНИЯ*

Для получения индивидуального плана питания необходимо сначала заполнить профиль.

Используйте команду /profile или кнопку 'Профиль'."""
        await message.answer(text, reply_markup=main_menu(), parse_mode='Markdown')
        return

    # Получаем данные пользователя
    goal = user_data['profile'].get('goal', 'maintenance')
    gender = user_data['profile'].get('gender', 'male')
    calories = user_data['calculations'].get('calories', 2500)

    # Получаем адаптивный план питания
    plan = AdaptiveNutritionist.get_nutrition_plan(goal, calories, gender)

    await message.answer(plan, reply_markup=main_menu(), parse_mode='Markdown')

def register_handlers(dp):
    """Регистрация обработчиков"""
    dp.register_message_handler(send_nutrition_plan, commands=['nutrition'], state="*")
    dp.register_message_handler(send_nutrition_plan, lambda m: m.text == "🥗 План питания", state="*")