"""
Обработчики для тренировок с выбором типа
"""
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup

from app.keyboards.builders import main_menu, training_type_keyboard
from app.services.calculator import UserDataStorage
from app.services.trainer import AdaptiveTrainer

class TrainingStates(StatesGroup):
    choose_type = State()

async def start_workout_program(message: types.Message, state: FSMContext):
    """Начало выбора программы тренировок"""
    await state.finish()

    # Проверяем, есть ли профиль
    user_data = UserDataStorage.get_profile(message.from_user.id)

    if not user_data:
        text = """*💪 Программы тренировок*

Для получения индивидуальной программы необходимо сначала пройти анкету.

Нажми '📝 Пройти анкету' и ответь на 6 вопросов!"""
        await message.answer(text, reply_markup=main_menu(), parse_mode='Markdown')
        return

    # Показываем выбор типа тренировок
    goal = user_data['profile'].get('goal', 'muscle_gain')

    if goal in ['weight_loss', 'endurance']:
        types_text = """*Выбери тип тренировок:*

*🤸‍♂️ Фулбоди* - тренировка всего тела за одно занятие, идеально для похудения и начинающих

*🔙 Назад* - вернуться в меню"""
    else:
        types_text = """*Выбери тип тренировок:*

*🏋️‍♂️ Бодибилдинг* - акцент на мышечный рост, эстетику, пропорции

*🏆 Пауэрлифтинг* - развитие максимальной силы в трех упражнениях

*🤸‍♂️ Фулбоди* - тренировка всего тела, баланс силы и выносливости

*🔙 Назад* - вернуться в меню"""

    await message.answer(types_text, reply_markup=training_type_keyboard(), parse_mode='Markdown')
    await TrainingStates.choose_type.set()

async def process_training_type(message: types.Message, state: FSMContext):
    """Обработка выбора типа тренировок"""
    if message.text == "🔙 Назад":
        await state.finish()
        await message.answer("Выбор тренировок отменен.", reply_markup=main_menu())
        return

    # Получаем данные пользователя
    user_data = UserDataStorage.get_profile(message.from_user.id)
    if not user_data:
        await state.finish()
        await message.answer("Профиль не найден. Пройди анкету заново.", reply_markup=main_menu())
        return

    goal = user_data['profile'].get('goal', 'muscle_gain')
    gender = user_data['profile'].get('gender', 'male')
    training_type = message.text

    # Получаем программу
    program = AdaptiveTrainer.get_workout_program(goal, gender, training_type)

    await message.answer(program, reply_markup=main_menu(), parse_mode='Markdown')
    await state.finish()

def register_handlers(dp):
    """Регистрация обработчиков"""
    dp.register_message_handler(start_workout_program, commands=['workout', 'training'], state="*")
    dp.register_message_handler(start_workout_program, lambda m: m.text == "💪 Программа тренировок", state="*")
    dp.register_message_handler(process_training_type, state=TrainingStates.choose_type)