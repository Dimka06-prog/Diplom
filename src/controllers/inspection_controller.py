"""
Контроллер для управления техническими осмотрами
"""

from typing import List, Optional, Dict, Any
from datetime import date
from src.utils.db_connection import get_db_connection


class InspectionController:
    """Контроллер для управления техническими осмотрами"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_inspection(self, vehicle_id: int, inspection_date: date, 
                         next_inspection_date: date, result: str, 
                         inspector_name: str = '', notes: str = '') -> int:
        """Создает запись о техосмотре"""
        query = """
        INSERT INTO technical_inspections 
        (vehicle_id, inspection_date, next_inspection_date, result, inspector_name, notes)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, inspection_date, next_inspection_date, 
                                 result, inspector_name, notes))
            self.db.commit()
            inspection_id = cursor.lastrowid
            return inspection_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании записи о техосмотре: {e}")
    
    def get_inspection_by_id(self, inspection_id: int) -> Optional[Dict[str, Any]]:
        """Получает запись о техосмотре по ID"""
        query = """
        SELECT ti.*, v.brand, v.model, v.license_plate
        FROM technical_inspections ti
        JOIN vehicles v ON ti.vehicle_id = v.id
        WHERE ti.id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (inspection_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении записи о техосмотре: {e}")
    
    def get_vehicle_inspections(self, vehicle_id: int) -> List[Dict[str, Any]]:
        """Получает историю техосмотров ТС"""
        query = """
        SELECT * FROM technical_inspections
        WHERE vehicle_id = %s
        ORDER BY inspection_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении истории техосмотров: {e}")
    
    def get_upcoming_inspections(self, days: int = 30) -> List[Dict[str, Any]]:
        """Получает список предстоящих техосмотров"""
        query = """
        SELECT ti.*, v.brand, v.model, v.license_plate
        FROM technical_inspections ti
        JOIN vehicles v ON ti.vehicle_id = v.id
        WHERE ti.next_inspection_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL %s DAY)
        ORDER BY ti.next_inspection_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (days,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении предстоящих техосмотров: {e}")
    
    def get_expired_inspections(self) -> List[Dict[str, Any]]:
        """Получает список ТС с просроченным техосмотром"""
        query = """
        SELECT ti.*, v.brand, v.model, v.license_plate
        FROM technical_inspections ti
        JOIN vehicles v ON ti.vehicle_id = v.id
        WHERE ti.next_inspection_date < CURDATE()
        ORDER BY ti.next_inspection_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении просроченных техосмотров: {e}")
    
    def update_inspection(self, inspection_id: int, next_inspection_date: date, 
                         result: str, notes: str = '') -> bool:
        """Обновляет запись о техосмотре"""
        query = """
        UPDATE technical_inspections
        SET next_inspection_date = %s, result = %s, notes = %s
        WHERE id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (next_inspection_date, result, notes, inspection_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при обновлении записи о техосмотре: {e}")
