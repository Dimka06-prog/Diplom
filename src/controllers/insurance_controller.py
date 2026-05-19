"""
Контроллер для управления страховыми полисами
"""

from typing import List, Optional, Dict, Any
from datetime import date
from src.utils.db_connection import get_db_connection


class InsuranceController:
    """Контроллер для управления страховыми полисами"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_insurance(self, vehicle_id: int, policy_number: str, 
                        insurance_company: str, policy_type: str,
                        start_date: date, end_date: date, 
                        premium_amount: float = 0.0) -> int:
        """Создает запись о страховом полисе"""
        query = """
        INSERT INTO insurance_policies 
        (vehicle_id, policy_number, insurance_company, policy_type, start_date, end_date, premium_amount)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, policy_number, insurance_company, 
                                 policy_type, start_date, end_date, premium_amount))
            self.db.commit()
            insurance_id = cursor.lastrowid
            return insurance_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании страхового полиса: {e}")
    
    def get_insurance_by_id(self, insurance_id: int) -> Optional[Dict[str, Any]]:
        """Получает страховой полис по ID"""
        query = """
        SELECT ip.*, v.brand, v.model, v.license_plate
        FROM insurance_policies ip
        JOIN vehicles v ON ip.vehicle_id = v.id
        WHERE ip.id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (insurance_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении страхового полиса: {e}")
    
    def get_vehicle_insurances(self, vehicle_id: int) -> List[Dict[str, Any]]:
        """Получает историю страховых полисов ТС"""
        query = """
        SELECT * FROM insurance_policies
        WHERE vehicle_id = %s
        ORDER BY start_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении истории страховых полисов: {e}")
    
    def get_active_insurances(self) -> List[Dict[str, Any]]:
        """Получает список активных страховых полисов"""
        query = """
        SELECT ip.*, v.brand, v.model, v.license_plate
        FROM insurance_policies ip
        JOIN vehicles v ON ip.vehicle_id = v.id
        WHERE ip.status = 'active' AND ip.end_date >= CURDATE()
        ORDER BY ip.end_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении активных полисов: {e}")
    
    def get_expiring_insurances(self, days: int = 30) -> List[Dict[str, Any]]:
        """Получает список полисов, которые скоро истекают"""
        query = """
        SELECT ip.*, v.brand, v.model, v.license_plate
        FROM insurance_policies ip
        JOIN vehicles v ON ip.vehicle_id = v.id
        WHERE ip.status = 'active' 
        AND ip.end_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL %s DAY)
        ORDER BY ip.end_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (days,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении истекающих полисов: {e}")
    
    def get_expired_insurances(self) -> List[Dict[str, Any]]:
        """Получает список просроченных полисов"""
        query = """
        SELECT ip.*, v.brand, v.model, v.license_plate
        FROM insurance_policies ip
        JOIN vehicles v ON ip.vehicle_id = v.id
        WHERE ip.status = 'active' AND ip.end_date < CURDATE()
        ORDER BY ip.end_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении просроченных полисов: {e}")
    
    def update_insurance_status(self, insurance_id: int, status: str) -> bool:
        """Обновляет статус полиса"""
        query = "UPDATE insurance_policies SET status = %s WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (status, insurance_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при обновлении статуса полиса: {e}")
