#!/usr/bin/env python3
"""
Скрипт запуска бота
"""
import sys
import os

# Добавляем текущую директорию в путь Python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == '__main__':
    print("=" * 60)
    print("🏋️‍♂️  ЗАПУСК ФОРМУЛА СИЛЫ БОТА")
    print("=" * 60)

    try:
        from app.bot import start_bot

        start_bot()
    except ImportError as e:
        print(f"❌ Ошибка импорта: {e}")
        print("\nПроверьте структуру файлов:")
        print("1. Папка 'app' должна содержать __init__.py")
        print("2. Все файлы должны быть созданы")
        print("3. Проверьте наличие точки входа app.bot")
    except KeyboardInterrupt:
        print("\n👋 Бот остановлен")
    except Exception as e:
        print(f"❌ Ошибка запуска: {e}")
        import traceback

        traceback.print_exc()