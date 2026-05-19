"""
Контроллер для управления привязкой водителей к транспортным средствам
"""

from typing import List, Optional, Dict, Any
from datetime import date
from src.utils.db_connection import get_db_connection


class AssignmentController:
    """Контроллер для управления назначениями водителей на ТС"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def assign_vehicle_to_driver(self, driver_id: int, vehicle_id: int, assigned_date: date) -> int:
        """Назначает ТС водителю"""
        query = """
        INSERT INTO driver_vehicle_assignments (driver_id, vehicle_id, assigned_date, status)
        VALUES (%s, %s, %s, 'active')
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id, vehicle_id, assigned_date))
            self.db.commit()
            assignment_id = cursor.lastrowid
            return assignment_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при назначении ТС: {e}")
    
    def return_vehicle(self, assignment_id: int, returned_date: date) -> bool:
        """Возвращает ТС от водителя"""
        query = """
        UPDATE driver_vehicle_assignments 
        SET returned_date = %s, status = 'completed'
        WHERE id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (returned_date, assignment_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при возврате ТС: {e}")
    
    def get_active_assignments(self) -> List[Dict[str, Any]]:
        """Получает список активных назначений"""
        query = """
        SELECT dva.*, d.full_name as driver_name, v.brand, v.model, v.license_plate
        FROM driver_vehicle_assignments dva
        JOIN drivers d ON dva.driver_id = d.id
        JOIN vehicles v ON dva.vehicle_id = v.id
        WHERE dva.status = 'active'
        ORDER BY dva.assigned_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении активных назначений: {e}")
    
    def get_driver_assignments(self, driver_id: int) -> List[Dict[str, Any]]:
        """Получает историю назначений водителя"""
        query = """
        SELECT dva.*, v.brand, v.model, v.license_plate
        FROM driver_vehicle_assignments dva
        JOIN vehicles v ON dva.vehicle_id = v.id
        WHERE dva.driver_id = %s
        ORDER BY dva.assigned_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении назначений водителя: {e}")
    
    def get_vehicle_assignments(self, vehicle_id: int) -> List[Dict[str, Any]]:
        """Получает историю назначений ТС"""
        query = """
        SELECT dva.*, d.full_name as driver_name
        FROM driver_vehicle_assignments dva
        JOIN drivers d ON dva.driver_id = d.id
        WHERE dva.vehicle_id = %s
        ORDER BY dva.assigned_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении назначений ТС: {e}")
    
    def get_current_assignment_for_driver(self, driver_id: int) -> Optional[Dict[str, Any]]:
        """Получает текущее активное назначение водителя"""
        query = """
        SELECT dva.*, v.brand, v.model, v.license_plate
        FROM driver_vehicle_assignments dva
        JOIN vehicles v ON dva.vehicle_id = v.id
        WHERE dva.driver_id = %s AND dva.status = 'active'
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении текущего назначения: {e}")
