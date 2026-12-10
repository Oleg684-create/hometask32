import json

CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "theme": "dark",
    "language": "uk",
    "notifications": True
}

try:
    with open(CONFIG_FILE, "r", encoding="utf-8") as file:
        config = json.load(file)
        print("Налаштування успішно завантажено:")
        
        print(f"- Поточна тема: {config.get('theme')}")
        print(f"- Мова інтерфейсу: {config.get('language')}")
        if config.get("notifications"):
            print("- Сповіщення увімкнено.")
        else:
            print("- Сповіщення вимкнено.")

except FileNotFoundError:
    print(f"Помилка: Файл конфігурації '{CONFIG_FILE}' не знайдено.")
    choice = input("Бажаєте створити новий файл із налаштуваннями за замовчуванням? (так/ні): ").strip().lower()
    
    if choice in ("так", "yes", "y", "т"):
        with open(CONFIG_FILE, "w", encoding="utf-8") as file:
            json.dump(DEFAULT_CONFIG, file, indent=4, ensure_ascii=False)
        print(f"Файл '{CONFIG_FILE}' успішно створено з дефолтними налаштуваннями.")
    else:
        print("Створення файлу скасовано.")

finally:
    print("Операцію роботи з конфігурацією завершено.")
