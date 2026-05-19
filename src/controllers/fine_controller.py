"""
Контроллер для управления штрафами
"""

from typing import List, Optional, Dict, Any
from datetime import date
from src.utils.db_connection import get_db_connection


class FineController:
    """Контроллер для управления штрафами"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_fine(self, driver_id: Optional[int], vehicle_id: Optional[int],
                   fine_date: date, fine_number: str, amount: float,
                   reason: str, gibdd_reference: str = '') -> int:
        """Создает запись о штрафе"""
        query = """
        INSERT INTO fines 
        (driver_id, vehicle_id, fine_date, fine_number, amount, reason, gibdd_reference)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id, vehicle_id, fine_date, fine_number, 
                                 amount, reason, gibdd_reference))
            self.db.commit()
            fine_id = cursor.lastrowid
            return fine_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании записи о штрафе: {e}")
    
    def get_fine_by_id(self, fine_id: int) -> Optional[Dict[str, Any]]:
        """Получает штраф по ID"""
        query = """
        SELECT f.*, 
               COALESCE(d.full_name, 'Не указан') as driver_name,
               COALESCE(CONCAT(v.brand, ' ', v.model, ' (', v.license_plate, ')'), 'Не указано') as vehicle_info
        FROM fines f
        LEFT JOIN drivers d ON f.driver_id = d.id
        LEFT JOIN vehicles v ON f.vehicle_id = v.id
        WHERE f.id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (fine_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении штрафа: {e}")
    
    def get_driver_fines(self, driver_id: int) -> List[Dict[str, Any]]:
        """Получает штрафы водителя"""
        query = """
        SELECT f.*, v.brand, v.model, v.license_plate
        FROM fines f
        LEFT JOIN vehicles v ON f.vehicle_id = v.id
        WHERE f.driver_id = %s
        ORDER BY f.fine_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении штрафов водителя: {e}")
    
    def get_vehicle_fines(self, vehicle_id: int) -> List[Dict[str, Any]]:
        """Получает штрафы ТС"""
        query = """
        SELECT f.*, d.full_name as driver_name
        FROM fines f
        LEFT JOIN drivers d ON f.driver_id = d.id
        WHERE f.vehicle_id = %s
        ORDER BY f.fine_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении штрафов ТС: {e}")
    
    def get_unpaid_fines(self) -> List[Dict[str, Any]]:
        """Получает список неоплаченных штрафов"""
        query = """
        SELECT f.*, 
               COALESCE(d.full_name, 'Не указан') as driver_name,
               COALESCE(CONCAT(v.brand, ' ', v.model, ' (', v.license_plate, ')'), 'Не указано') as vehicle_info
        FROM fines f
        LEFT JOIN drivers d ON f.driver_id = d.id
        LEFT JOIN vehicles v ON f.vehicle_id = v.id
        WHERE f.status = 'unpaid'
        ORDER BY f.fine_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении неоплаченных штрафов: {e}")
    
    def mark_fine_as_paid(self, fine_id: int, payment_date: date) -> bool:
        """Отмечает штраф как оплаченный"""
        query = """
        UPDATE fines 
        SET status = 'paid', payment_date = %s
        WHERE id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (payment_date, fine_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при отметке штрафа как оплаченного: {e}")
    
    def get_fines_statistics(self, start_date: date, end_date: date) -> Dict[str, Any]:
        """Получает статистику по штрафам за период"""
        query = """
        SELECT 
            COUNT(*) as total_fines,
            SUM(CASE WHEN status = 'unpaid' THEN amount ELSE 0 END) as unpaid_amount,
            SUM(CASE WHEN status = 'paid' THEN amount ELSE 0 END) as paid_amount,
            SUM(amount) as total_amount
        FROM fines
        WHERE fine_date BETWEEN %s AND %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (start_date, end_date))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении статистики штрафов: {e}")
