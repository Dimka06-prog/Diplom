"""
Модуль для подключения к базе данных MySQL
"""

import mysql.connector
from mysql.connector import Error
from config.config import DB_CONFIG


class DatabaseConnection:
    """Класс для управления подключением к базе данных"""
    
    _instance = None
    _connection = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance
    
    def connect(self):
        """Создает подключение к базе данных"""
        try:
            if self._connection is None or not self._connection.is_connected():
                self._connection = mysql.connector.connect(**DB_CONFIG)
                print("Подключение к базе данных успешно установлено")
            return self._connection
        except Error as e:
            print(f"Ошибка подключения к базе данных: {e}")
            raise
    
    def disconnect(self):
        """Закрывает подключение к базе данных"""
        if self._connection and self._connection.is_connected():
            self._connection.close()
            print("Подключение к базе данных закрыто")
    
    def get_cursor(self):
        """Возвращает курсор для выполнения запросов"""
        if self._connection is None or not self._connection.is_connected():
            self.connect()
        return self._connection.cursor(dictionary=True)
    
    def commit(self):
        """Фиксирует изменения в базе данных"""
        if self._connection:
            self._connection.commit()
    
    def rollback(self):
        """Откатывает изменения в базе данных"""
        if self._connection:
            self._connection.rollback()


def get_db_connection():
    """Возвращает экземпляр подключения к базе данных"""
    return DatabaseConnection()
