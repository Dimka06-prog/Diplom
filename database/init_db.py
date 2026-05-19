"""
Скрипт для инициализации базы данных
"""

import mysql.connector
from mysql.connector import Error
import sys
import os

# Добавляем родительскую директорию в путь
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config.config import DB_CONFIG


def create_database():
    """Создает базу данных"""
    try:
        # Подключаемся без указания базы данных
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            charset=DB_CONFIG['charset']
        )
        cursor = connection.cursor()
        
        # Создаем базу данных
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print(f"База данных {DB_CONFIG['database']} создана или уже существует")
        
        cursor.close()
        connection.close()
        return True
    except Error as e:
        print(f"Ошибка при создании базы данных: {e}")
        return False


def execute_schema():
    """Выполняет schema.sql"""
    schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
    
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Читаем и выполняем schema.sql
        with open(schema_path, 'r', encoding='utf-8') as file:
            sql_script = file.read()
            
        # Разделяем скрипт на отдельные команды
        sql_commands = sql_script.split(';')
        
        for command in sql_commands:
            command = command.strip()
            if command:
                try:
                    cursor.execute(command)
                except Error as e:
                    print(f"Ошибка при выполнении команды: {e}")
                    print(f"Команда: {command[:100]}...")
        
        connection.commit()
        print("Схема базы данных успешно создана")
        
        cursor.close()
        connection.close()
        return True
    except Error as e:
        print(f"Ошибка при выполнении schema.sql: {e}")
        return False


def execute_seed_data():
    """Выполняет seed_data.sql"""
    seed_path = os.path.join(os.path.dirname(__file__), 'seed_data.sql')
    
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        # Читаем и выполняем seed_data.sql
        with open(seed_path, 'r', encoding='utf-8') as file:
            sql_script = file.read()
            
        # Разделяем скрипт на отдельные команды
        sql_commands = sql_script.split(';')
        
        for command in sql_commands:
            command = command.strip()
            if command:
                try:
                    cursor.execute(command)
                except Error as e:
                    print(f"Ошибка при выполнении команды: {e}")
                    print(f"Команда: {command[:100]}...")
        
        connection.commit()
        print("Тестовые данные успешно добавлены")
        
        cursor.close()
        connection.close()
        return True
    except Error as e:
        print(f"Ошибка при выполнении seed_data.sql: {e}")
        return False


def main():
    """Главная функция"""
    print("=== Инициализация базы данных Таксопарк ===\n")
    
    # Проверяем пароль
    if not DB_CONFIG['password']:
        print("ВНИМАНИЕ: Пароль MySQL не установлен в config/config.py")
        print("Пожалуйста, установите пароль в файле конфигурации")
        return
    
    # Создаем базу данных
    print("1. Создание базы данных...")
    if not create_database():
        print("Не удалось создать базу данных")
        return
    
    # Выполняем схему
    print("\n2. Создание таблиц...")
    if not execute_schema():
        print("Не удалось создать таблицы")
        return
    
    # Добавляем тестовые данные
    print("\n3. Добавление тестовых данных...")
    if not execute_seed_data():
        print("Не удалось добавить тестовые данные")
        return
    
    print("\n=== Инициализация базы данных завершена успешно ===")
    print("\nДанные для входа:")
    print("Логин: admin")
    print("Пароль: admin123")
    print("\nДругие тестовые пользователи:")
    print("dispatcher1 / admin123")
    print("driver1 / admin123")
    print("и т.д.")


if __name__ == '__main__':
    main()
