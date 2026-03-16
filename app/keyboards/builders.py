from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

def main_menu():
    """Главное меню Формула Силы"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    buttons = [
        KeyboardButton("📊 Мой профиль"),
        KeyboardButton("📝 Заполнить анкету"),
        KeyboardButton("💪 Программа тренировок"),
        KeyboardButton("🥗 План питания"),
        KeyboardButton("📚 Гайды"),
        KeyboardButton("ℹ️ О боте")
    ]
    kb.add(*buttons)
    return kb

def gender_keyboard():
    """Выбор пола"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("👨 Мужской"))
    kb.add(KeyboardButton("👩 Женский"))
    kb.add(KeyboardButton("🚫 Отмена"))
    return kb

def activity_keyboard():
    """Уровень активности"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("🪑 Сидячий"))
    kb.add(KeyboardButton("🚶‍♂️ Легкая"))
    kb.add(KeyboardButton("🏃‍♂️ Умеренная"))
    kb.add(KeyboardButton("🏋️‍♂️ Активная"))
    kb.add(KeyboardButton("🚴‍♂️ Очень активный"))
    return kb

def goal_keyboard():
    """Цель"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("👇 Похудеть"))
    kb.add(KeyboardButton("💪 Набрать массу"))
    kb.add(KeyboardButton("⚖️ Поддержать форму"))
    kb.add(KeyboardButton("🏃‍♂️ Развить выносливость"))
    return kb

def training_type_keyboard():
    """Тип тренировок"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add(
        KeyboardButton("🏋️‍♂️ Бодибилдинг"),
        KeyboardButton("🏆 Пауэрлифтинг"),
        KeyboardButton("🤸‍♂️ Фулбоди"),
        KeyboardButton("🔙 Назад")
    )
    return kb

def cancel_keyboard():
    """Отмена"""
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("🚫 Отмена"))
    return kb