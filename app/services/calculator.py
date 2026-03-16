"""
Калькулятор калорий и БЖУ - РЕАЛИСТИЧНЫЙ
"""


class CalorieCalculator:
    """Калькулятор калорий и БЖУ"""

    @staticmethod
    def calculate_bmr(weight, height, age, gender):
        """Базальный метаболизм (формула Миффлина-Сан Жеора)"""
        if gender == 'male':
            return (10 * weight) + (6.25 * height) - (5 * age) + 5
        else:
            return (10 * weight) + (6.25 * height) - (5 * age) - 161

    @staticmethod
    def calculate_daily_calories(weight, height, age, gender, activity, goal):
        """
        Суточная норма калорий
        """
        # Базовый метаболизм
        bmr = CalorieCalculator.calculate_bmr(weight, height, age, gender)

        # РЕАЛИСТИЧНЫЕ коэффициенты
        activity_multipliers = {
            'sedentary': 1.2,  # Мало движения
            'light': 1.375,  # Легкая активность
            'moderate': 1.5,  # Умеренная (3-4 тренировки)
            'active': 1.65,  # Активный (5-6 тренировок)
            'very_active': 1.75  # Очень активный (профессионал)
        }

        # Цели (дефицит/профицит в %)
        goal_multipliers = {
            'weight_loss': 0.85,  # Дефицит 15%
            'muscle_gain': 1.10,  # Профицит 10%
            'maintenance': 1.0,  # Поддержание
            'endurance': 1.05  # Немного больше
        }

        # Применяем
        activity_mult = activity_multipliers.get(activity, 1.5)
        goal_mult = goal_multipliers.get(goal, 1.0)

        calories = bmr * activity_mult * goal_mult

        # Округляем
        return round(calories / 50) * 50

    @staticmethod
    def calculate_macros(calories, weight, goal, gender):
        """
        Расчет БЖУ
        """
        # Белки (г/кг веса)
        if goal == 'muscle_gain':
            protein_ratio = 2.0
        elif goal == 'weight_loss':
            protein_ratio = 2.2
        else:
            protein_ratio = 1.8

        proteins = weight * protein_ratio

        # Жиры (25-30% калорий)
        fat_ratio = 0.25
        if goal == 'muscle_gain':
            fat_ratio = 0.30

        fat_calories = calories * fat_ratio
        fats = fat_calories / 9

        # Углеводы (остаток)
        protein_calories = proteins * 4
        carb_calories = calories - protein_calories - fat_calories
        carbs = carb_calories / 4

        return {
            'proteins': round(proteins, 0),
            'fats': round(fats, 0),
            'carbs': round(carbs, 0),
            'calories': round(calories, 0)
        }

    @staticmethod
    def calculate_all(weight, height, age, gender, activity, goal):
        """
        Полный расчет
        """
        calories = CalorieCalculator.calculate_daily_calories(
            weight, height, age, gender, activity, goal
        )

        macros = CalorieCalculator.calculate_macros(
            calories, weight, goal, gender
        )

        bmr = CalorieCalculator.calculate_bmr(weight, height, age, gender)

        return {
            'bmr': round(bmr, 0),
            **macros
        }


class UserDataStorage:
    """Хранение данных пользователя"""
    user_profiles = {}

    @classmethod
    def save_profile(cls, user_id, data, calculations):
        """Сохранить профиль пользователя"""
        cls.user_profiles[user_id] = {
            'profile': data,
            'calculations': calculations
        }

    @classmethod
    def get_profile(cls, user_id):
        """Получить профиль пользователя"""
        return cls.user_profiles.get(user_id)

    @classmethod
    def get_user_goal(cls, user_id):
        """Получить цель пользователя"""
        profile = cls.get_profile(user_id)
        if profile:
            return profile['profile'].get('goal')
        return None