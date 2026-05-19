"""
Контроллер для управления водителями
"""

from typing import List, Optional
from datetime import date
from src.models.driver import Driver
from src.utils.db_connection import get_db_connection


class DriverController:
    """Контроллер для CRUD операций с водителями"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_driver(self, driver: Driver) -> int:
        """Создает нового водителя в базе данных"""
        query = """
        INSERT INTO drivers (full_name, license_number, license_expiry, phone, address, hire_date, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (
                driver.full_name,
                driver.license_number,
                driver.license_expiry,
                driver.phone,
                driver.address,
                driver.hire_date,
                driver.status
            ))
            self.db.commit()
            driver_id = cursor.lastrowid
            driver.id = driver_id
            return driver_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании водителя: {e}")
    
    def get_driver_by_id(self, driver_id: int) -> Optional[Driver]:
        """Получает водителя по ID"""
        query = "SELECT * FROM drivers WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id,))
            result = cursor.fetchone()
            if result:
                return Driver.from_dict(result)
            return None
        except Exception as e:
            raise Exception(f"Ошибка при получении водителя: {e}")
    
    def get_all_drivers(self) -> List[Driver]:
        """Получает список всех водителей"""
        query = "SELECT * FROM drivers ORDER BY full_name"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            results = cursor.fetchall()
            return [Driver.from_dict(result) for result in results]
        except Exception as e:
            raise Exception(f"Ошибка при получении списка водителей: {e}")
    
    def get_drivers_by_status(self, status: str) -> List[Driver]:
        """Получает водителей по статусу"""
        query = "SELECT * FROM drivers WHERE status = %s ORDER BY full_name"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (status,))
            results = cursor.fetchall()
            return [Driver.from_dict(result) for result in results]
        except Exception as e:
            raise Exception(f"Ошибка при получении водителей по статусу: {e}")
    
    def update_driver(self, driver: Driver) -> bool:
        """Обновляет данные водителя"""
        query = """
        UPDATE drivers 
        SET full_name = %s, license_number = %s, license_expiry = %s,
            phone = %s, address = %s, status = %s
        WHERE id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (
                driver.full_name,
                driver.license_number,
                driver.license_expiry,
                driver.phone,
                driver.address,
                driver.status,
                driver.id
            ))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при обновлении водителя: {e}")
    
    def delete_driver(self, driver_id: int) -> bool:
        """Удаляет водителя"""
        query = "DELETE FROM drivers WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id,))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при удалении водителя: {e}")
    
    def search_drivers(self, search_term: str) -> List[Driver]:
        """Поиск водителей по ФИО или номеру лицензии"""
        query = """
        SELECT * FROM drivers 
        WHERE full_name LIKE %s OR license_number LIKE %s
        ORDER BY full_name
        """
        try:
            cursor = self.db.get_cursor()
            search_pattern = f"%{search_term}%"
            cursor.execute(query, (search_pattern, search_pattern))
            results = cursor.fetchall()
            return [Driver.from_dict(result) for result in results]
        except Exception as e:
            raise Exception(f"Ошибка при поиске водителей: {e}")
