from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup

from app.keyboards.builders import (
    gender_keyboard, activity_keyboard, goal_keyboard,
    cancel_keyboard, main_menu
)
from app.services.calculator import CalorieCalculator, UserDataStorage


class ProfileStates(StatesGroup):
    gender = State()
    age = State()
    weight = State()
    height = State()
    activity = State()
    goal = State()


# ========== КОМАНДЫ ==========

async def start_profile(message: types.Message):
    """Начало анкеты"""
    await message.answer(
        "*📝 Анкета Формула Силы*\n\n"
        "Ответь на 6 вопросов, и я создам для тебя индивидуальную программу!\n\n"
        "*1. Твой пол?*",
        reply_markup=gender_keyboard(),
        parse_mode='Markdown'
    )
    await ProfileStates.gender.set()


async def show_profile(message: types.Message, state: FSMContext):
    """Показать текущий профиль"""
    await state.finish()

    user_data = UserDataStorage.get_profile(message.from_user.id)

    if not user_data:
        await message.answer(
            "У вас еще нет заполненного профиля.\n"
            "Используйте '📝 Заполнить анкету' для создания профиля.",
            reply_markup=main_menu()
        )
        return

    data = user_data['profile']
    calculations = user_data['calculations']

    # Тексты для отображения
    gender_text = "👨 Мужской" if data.get('gender') == 'male' else "👩 Женский"

    activity_map = {
        "sedentary": "🪑 Сидячий",
        "light": "🚶‍♂️ Легкая",
        "moderate": "🏃‍♂️ Умеренная",
        "active": "🏋️‍♂️ Активный",
        "very_active": "🚴‍♂️ Очень активный"
    }
    activity_text = activity_map.get(data.get('activity', 'moderate'), '🏃‍♂️ Умеренная')

    goal_map = {
        "weight_loss": "👇 Похудеть",
        "muscle_gain": "💪 Набрать массу",
        "maintenance": "⚖️ Поддержать",
        "endurance": "🏃‍♂️ Выносливость"
    }
    goal_text = goal_map.get(data.get('goal', 'maintenance'), '⚖️ Поддержать')

    response = f"""*📊 Ваш профиль:*

• Пол: {gender_text}
• Возраст: {data.get('age', 'Не указан')} лет
• Вес: {data.get('weight', 'Не указан')} кг
• Рост: {data.get('height', 'Не указан')} см
• Активность: {activity_text}
• Цель: {goal_text}

*📈 Рекомендации:*
• Калории: {calculations.get('calories', 0)} ккал/день
• Белки: {calculations.get('proteins', 0)} г
• Жиры: {calculations.get('fats', 0)} г  
• Углеводы: {calculations.get('carbs', 0)} г

Используйте '📝 Заполнить анкету' для изменения данных."""

    await message.answer(response, reply_markup=main_menu(), parse_mode='Markdown')


# ========== ОБРАБОТКА ОТВЕТОВ ==========

async def process_gender(message: types.Message, state: FSMContext):
    """Обработка пола"""
    if message.text == "🚫 Отмена":
        await state.finish()
        await message.answer("Анкета отменена.", reply_markup=main_menu())
        return

    gender_map = {"👨 Мужской": "male", "👩 Женский": "female"}

    if message.text not in gender_map:
        await message.answer("Пожалуйста, выберите пол из кнопок:")
        return

    await state.update_data(gender=gender_map[message.text])
    await message.answer(
        f"✅ *Пол:* {message.text}\n\n"
        "*2. Сколько вам лет?*\n"
        "(введите число, например: 25)",
        reply_markup=cancel_keyboard(),
        parse_mode='Markdown'
    )
    await ProfileStates.age.set()


async def process_age(message: types.Message, state: FSMContext):
    """Обработка возраста"""
    if message.text == "🚫 Отмена":
        await state.finish()
        await message.answer("Анкета отменена.", reply_markup=main_menu())
        return

    try:
        age = int(message.text)
        if age < 10 or age > 100:
            await message.answer("Пожалуйста, введите реальный возраст (10-100 лет):")
            return
    except ValueError:
        await message.answer("Пожалуйста, введите число (ваш возраст в годах):")
        return

    await state.update_data(age=age)
    await message.answer(
        f"✅ *Возраст:* {age} лет\n\n"
        "*3. Ваш вес?*\n"
        "(введите в кг, например: 70.5)",
        reply_markup=cancel_keyboard(),
        parse_mode='Markdown'
    )
    await ProfileStates.weight.set()


async def process_weight(message: types.Message, state: FSMContext):
    """Обработка веса"""
    if message.text == "🚫 Отмена":
        await state.finish()
        await message.answer("Анкета отменена.", reply_markup=main_menu())
        return

    try:
        weight = float(message.text.replace(',', '.'))
        if weight < 20 or weight > 300:
            await message.answer("Пожалуйста, введите реальный вес (20-300 кг):")
            return
    except ValueError:
        await message.answer("Пожалуйста, введите число (вес в килограммах):")
        return

    await state.update_data(weight=weight)
    await message.answer(
        f"✅ *Вес:* {weight} кг\n\n"
        "*4. Ваш рост?*\n"
        "(введите в см, например: 180)",
        reply_markup=cancel_keyboard(),
        parse_mode='Markdown'
    )
    await ProfileStates.height.set()


async def process_height(message: types.Message, state: FSMContext):
    """Обработка роста"""
    if message.text == "🚫 Отмена":
        await state.finish()
        await message.answer("Анкета отменена.", reply_markup=main_menu())
        return

    try:
        height = int(message.text)
        if height < 100 or height > 250:
            await message.answer("Пожалуйста, введите реальный рост (100-250 см):")
            return
    except ValueError:
        await message.answer("Пожалуйста, введите число (рост в сантиметрах):")
        return

    await state.update_data(height=height)

    # Пояснение перед выбором активности
    explanation = """*5. Ваш уровень активности?*

*Пояснения:*
• *🪑 Сидячий* - офисная работа, мало движения
• *🚶‍♂️ Легкая* - легкие прогулки 1-3 раза в неделю  
• *🏃‍♂️ Умеренная* - тренировки 3-5 раз в неделю
• *🏋️‍♂️ Активный* - тренировки 5-6 раз в неделю
• *🚴‍♂️ Очень активный* - спортсмен или физ. работа

*Выбирайте честно!* От этого зависит точность расчета."""

    await message.answer(explanation, parse_mode='Markdown')
    await message.answer("Выберите ваш уровень:", reply_markup=activity_keyboard())
    await ProfileStates.activity.set()


async def process_activity(message: types.Message, state: FSMContext):
    """Обработка активности"""
    activity_map = {
        "🪑 Сидячий": "sedentary",
        "🚶‍♂️ Легкая": "light",
        "🏃‍♂️ Умеренная": "moderate",
        "🏋️‍♂️ Активный": "active",
        "🚴‍♂️ Очень активный": "very_active"
    }

    if message.text not in activity_map:
        await message.answer("Пожалуйста, выберите уровень активности из кнопок:")
        return

    await state.update_data(activity=activity_map[message.text])

    # Пояснение перед выбором цели
    goal_explanation = """*6. Ваша цель?*

*Пояснения:*
• *👇 Похудеть* - снизить вес и процент жира
• *💪 Набрать массу* - увеличить мышечную массу  
• *⚖️ Поддержать* - сохранить текущую форму
• *🏃‍♂️ Выносливость* - улучшить кардио-выносливость

*Цель влияет на программу тренировок и питание!*"""

    await message.answer(goal_explanation, parse_mode='Markdown')
    await message.answer("Выберите вашу цель:", reply_markup=goal_keyboard())
    await ProfileStates.goal.set()


async def process_goal(message: types.Message, state: FSMContext):
    """Обработка цели и расчет"""
    goal_map = {
        "👇 Похудеть": "weight_loss",
        "💪 Набрать массу": "muscle_gain",
        "⚖️ Поддержать форму": "maintenance",
        "🏃‍♂️ Развить выносливость": "endurance"
    }

    if message.text not in goal_map:
        await message.answer("Пожалуйста, выберите цель из кнопок:")
        return

    await state.update_data(goal=goal_map[message.text])

    # Получаем все данные
    data = await state.get_data()

    # Расчет
    result = CalorieCalculator.calculate_all(
        weight=data['weight'],
        height=data['height'],
        age=data['age'],
        gender=data['gender'],
        activity=data['activity'],
        goal=data['goal']
    )

    # Тексты для отображения
    gender_text = "👨 Мужской" if data['gender'] == 'male' else "👩 Женский"

    activity_display = {
        "sedentary": "🪑 Сидячий",
        "light": "🚶‍♂️ Легкая",
        "moderate": "🏃‍♂️ Умеренная",
        "active": "🏋️‍♂️ Активный",
        "very_active": "🚴‍♂️ Очень активный"
    }.get(data['activity'], "🏃‍♂️ Умеренная")

    # Формируем ответ
    response = f"""🎉 *Анкета завершена!*

*Ваш профиль:*
• Пол: {gender_text}
• Возраст: {data['age']} лет
• Вес: {data['weight']} кг
• Рост: {data['height']} см
• Активность: {activity_display}
• Цель: {message.text}

*Рекомендации по питанию:*
• Суточная норма: {result['calories']} ккал
• Белки: {result['proteins']} г
• Жиры: {result['fats']} г  
• Углеводы: {result['carbs']} г

*Рекомендации по тренировкам:*
• Частота: 3-4 раза в неделю
• Длительность: 45-60 минут
• Тип: {'силовые + кардио' if data['goal'] == 'weight_loss' else 'силовые'}
• Отдых между подходами: 60-90 секунд

*💡 Совет:*
Пейте 2-3 литра воды в день и спите 7-8 часов!"""

    await message.answer(response, reply_markup=main_menu(), parse_mode='Markdown')

    # Сохраняем данные пользователя
    UserDataStorage.save_profile(
        user_id=message.from_user.id,
        data=data,
        calculations=result
    )

    await state.finish()


# ========== РЕГИСТРАЦИЯ ==========

def register_handlers(dp):
    """Регистрация всех обработчиков профиля"""
    # Команды
    dp.register_message_handler(start_profile, commands=['profile'], state="*")
    dp.register_message_handler(show_profile, commands=['myprofile'], state="*")

    # Кнопки
    dp.register_message_handler(start_profile, lambda m: m.text == "📝 Заполнить анкету", state="*")
    dp.register_message_handler(show_profile, lambda m: m.text == "📊 Мой профиль", state="*")

    # Состояния FSM
    dp.register_message_handler(process_gender, state=ProfileStates.gender)
    dp.register_message_handler(process_age, state=ProfileStates.age)
    dp.register_message_handler(process_weight, state=ProfileStates.weight)
    dp.register_message_handler(process_height, state=ProfileStates.height)
    dp.register_message_handler(process_activity, state=ProfileStates.activity)
    dp.register_message_handler(process_goal, state=ProfileStates.goal)