"""
Контроллер для управления записями пробега
"""

from typing import List, Optional, Dict, Any
from datetime import date
from src.utils.db_connection import get_db_connection


class MileageController:
    """Контроллер для управления записями пробега"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_mileage_record(self, vehicle_id: int, driver_id: int, 
                             record_date: date, start_mileage: int, 
                             end_mileage: int, notes: str = '') -> int:
        """Создает запись о пробеге"""
        distance = end_mileage - start_mileage
        if distance < 0:
            raise ValueError("Конечный пробег не может быть меньше начального")
        
        query = """
        INSERT INTO mileage_records 
        (vehicle_id, driver_id, record_date, start_mileage, end_mileage, distance, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, driver_id, record_date, 
                                 start_mileage, end_mileage, distance, notes))
            self.db.commit()
            
            # Обновляем текущий пробег ТС
            from src.controllers.vehicle_controller import VehicleController
            vehicle_ctrl = VehicleController()
            vehicle_ctrl.update_mileage(vehicle_id, end_mileage)
            
            record_id = cursor.lastrowid
            return record_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании записи о пробеге: {e}")
    
    def get_mileage_record_by_id(self, record_id: int) -> Optional[Dict[str, Any]]:
        """Получает запись о пробеге по ID"""
        query = """
        SELECT mr.*, d.full_name as driver_name, v.brand, v.model, v.license_plate
        FROM mileage_records mr
        JOIN drivers d ON mr.driver_id = d.id
        JOIN vehicles v ON mr.vehicle_id = v.id
        WHERE mr.id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (record_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении записи о пробеге: {e}")
    
    def get_vehicle_mileage_records(self, vehicle_id: int, 
                                   start_date: date = None, 
                                   end_date: date = None) -> List[Dict[str, Any]]:
        """Получает записи пробега ТС"""
        if start_date and end_date:
            query = """
            SELECT mr.*, d.full_name as driver_name
            FROM mileage_records mr
            JOIN drivers d ON mr.driver_id = d.id
            WHERE mr.vehicle_id = %s AND mr.record_date BETWEEN %s AND %s
            ORDER BY mr.record_date DESC
            """
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, start_date, end_date))
        else:
            query = """
            SELECT mr.*, d.full_name as driver_name
            FROM mileage_records mr
            JOIN drivers d ON mr.driver_id = d.id
            WHERE mr.vehicle_id = %s
            ORDER BY mr.record_date DESC
            """
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
        
        try:
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении записей пробега: {e}")
    
    def get_driver_mileage_records(self, driver_id: int, 
                                   start_date: date = None, 
                                   end_date: date = None) -> List[Dict[str, Any]]:
        """Получает записи пробега водителя"""
        if start_date and end_date:
            query = """
            SELECT mr.*, v.brand, v.model, v.license_plate
            FROM mileage_records mr
            JOIN vehicles v ON mr.vehicle_id = v.id
            WHERE mr.driver_id = %s AND mr.record_date BETWEEN %s AND %s
            ORDER BY mr.record_date DESC
            """
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id, start_date, end_date))
        else:
            query = """
            SELECT mr.*, v.brand, v.model, v.license_plate
            FROM mileage_records mr
            JOIN vehicles v ON mr.vehicle_id = v.id
            WHERE mr.driver_id = %s
            ORDER BY mr.record_date DESC
            """
            cursor = self.db.get_cursor()
            cursor.execute(query, (driver_id,))
        
        try:
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении записей пробега водителя: {e}")
    
    def get_total_mileage(self, vehicle_id: int, start_date: date, end_date: date) -> int:
        """Получает общий пробег ТС за период"""
        query = """
        SELECT SUM(distance) as total_distance
        FROM mileage_records
        WHERE vehicle_id = %s AND record_date BETWEEN %s AND %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, start_date, end_date))
            result = cursor.fetchone()
            return result['total_distance'] if result['total_distance'] else 0
        except Exception as e:
            raise Exception(f"Ошибка при подсчете общего пробега: {e}")
