"""
Контроллер для управления транспортными средствами
"""

from typing import List, Optional
from datetime import date
from src.models.vehicle import Vehicle
from src.utils.db_connection import get_db_connection


class VehicleController:
    """Контроллер для CRUD операций с транспортными средствами"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_vehicle(self, vehicle: Vehicle) -> int:
        """Создает новое транспортное средство в базе данных"""
        query = """
        INSERT INTO vehicles (brand, model, vin, license_plate, year, mileage, status, purchase_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (
                vehicle.brand,
                vehicle.model,
                vehicle.vin,
                vehicle.license_plate,
                vehicle.year,
                vehicle.mileage,
                vehicle.status,
                vehicle.purchase_date
            ))
            self.db.commit()
            vehicle_id = cursor.lastrowid
            vehicle.id = vehicle_id
            return vehicle_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании ТС: {e}")
    
    def get_vehicle_by_id(self, vehicle_id: int) -> Optional[Vehicle]:
        """Получает ТС по ID"""
        query = "SELECT * FROM vehicles WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
            result = cursor.fetchone()
            if result:
                return Vehicle.from_dict(result)
            return None
        except Exception as e:
            raise Exception(f"Ошибка при получении ТС: {e}")
    
    def get_all_vehicles(self) -> List[Vehicle]:
        """Получает список всех ТС"""
        query = "SELECT * FROM vehicles ORDER BY brand, model"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            results = cursor.fetchall()
            return [Vehicle.from_dict(result) for result in results]
        except Exception as e:
            raise Exception(f"Ошибка при получении списка ТС: {e}")
    
    def get_vehicles_by_status(self, status: str) -> List[Vehicle]:
        """Получает ТС по статусу"""
        query = "SELECT * FROM vehicles WHERE status = %s ORDER BY brand, model"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (status,))
            results = cursor.fetchall()
            return [Vehicle.from_dict(result) for result in results]
        except Exception as e:
            raise Exception(f"Ошибка при получении ТС по статусу: {e}")
    
    def update_vehicle(self, vehicle: Vehicle) -> bool:
        """Обновляет данные ТС"""
        query = """
        UPDATE vehicles 
        SET brand = %s, model = %s, vin = %s, license_plate = %s,
            year = %s, mileage = %s, status = %s
        WHERE id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (
                vehicle.brand,
                vehicle.model,
                vehicle.vin,
                vehicle.license_plate,
                vehicle.year,
                vehicle.mileage,
                vehicle.status,
                vehicle.id
            ))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при обновлении ТС: {e}")
    
    def delete_vehicle(self, vehicle_id: int) -> bool:
        """Удаляет ТС"""
        query = "DELETE FROM vehicles WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id,))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при удалении ТС: {e}")
    
    def search_vehicles(self, search_term: str) -> List[Vehicle]:
        """Поиск ТС по марке, модели, VIN или госномеру"""
        query = """
        SELECT * FROM vehicles 
        WHERE brand LIKE %s OR model LIKE %s OR vin LIKE %s OR license_plate LIKE %s
        ORDER BY brand, model
        """
        try:
            cursor = self.db.get_cursor()
            search_pattern = f"%{search_term}%"
            cursor.execute(query, (search_pattern, search_pattern, search_pattern, search_pattern))
            results = cursor.fetchall()
            return [Vehicle.from_dict(result) for result in results]
        except Exception as e:
            raise Exception(f"Ошибка при поиске ТС: {e}")
    
    def update_mileage(self, vehicle_id: int, new_mileage: int) -> bool:
        """Обновляет пробег ТС"""
        query = "UPDATE vehicles SET mileage = %s WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (new_mileage, vehicle_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при обновлении пробега: {e}")
    
    def update_vehicle_status(self, vehicle_id: int, status: str) -> bool:
        """Обновляет статус ТС"""
        query = "UPDATE vehicles SET status = %s WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (status, vehicle_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при обновлении статуса ТС: {e}")
