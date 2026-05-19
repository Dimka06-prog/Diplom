"""
Конфигурационный файл приложения
"""

import os
from pathlib import Path

# Базовые пути
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_DIR = BASE_DIR / "database"

# Конфигурация базы данных MySQL
DB_CONFIG = {
    'host': 'localhost',
    'port': 8889,
    'user': 'root',
    'password': 'root',
    'database': 'taxi_park',
    'charset': 'utf8mb4'
}

# Конфигурация приложения
APP_CONFIG = {
    'app_name': 'Система учета водителей и транспортных средств',
    'version': '1.0.0',
    'debug': True
}

# Настройки GIBDD API (заглушка для интеграции)
GIBDD_API_CONFIG = {
    'base_url': 'https://api.gibdd.gov.ru',
    'api_key': '',  # Установите API ключ
    'timeout': 30
}

# Настройки напоминаний (дней до события)
REMINDER_SETTINGS = {
    'inspection_days_before': 30,
    'insurance_days_before': 30,
    'license_expiry_days_before': 60
}
