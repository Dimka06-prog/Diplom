"""
Контроллер для управления напоминаниями
"""

from typing import List, Optional, Dict, Any
from datetime import date, timedelta
from src.utils.db_connection import get_db_connection
from config.config import REMINDER_SETTINGS


class ReminderController:
    """Контроллер для управления напоминаниями"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def create_reminder(self, vehicle_id: Optional[int], driver_id: Optional[int],
                       reminder_type: str, reminder_date: date, 
                       description: str) -> int:
        """Создает напоминание"""
        query = """
        INSERT INTO reminders 
        (vehicle_id, driver_id, reminder_type, reminder_date, description)
        VALUES (%s, %s, %s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, driver_id, reminder_type, 
                                 reminder_date, description))
            self.db.commit()
            reminder_id = cursor.lastrowid
            return reminder_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании напоминания: {e}")
    
    def get_reminder_by_id(self, reminder_id: int) -> Optional[Dict[str, Any]]:
        """Получает напоминание по ID"""
        query = """
        SELECT r.*, 
               COALESCE(v.brand, '') as vehicle_brand,
               COALESCE(v.model, '') as vehicle_model,
               COALESCE(v.license_plate, '') as vehicle_plate,
               COALESCE(d.full_name, '') as driver_name
        FROM reminders r
        LEFT JOIN vehicles v ON r.vehicle_id = v.id
        LEFT JOIN drivers d ON r.driver_id = d.id
        WHERE r.id = %s
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (reminder_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении напоминания: {e}")
    
    def get_pending_reminders(self) -> List[Dict[str, Any]]:
        """Получает список ожидающих напоминаний"""
        query = """
        SELECT r.*, 
               COALESCE(v.brand, '') as vehicle_brand,
               COALESCE(v.model, '') as vehicle_model,
               COALESCE(v.license_plate, '') as vehicle_plate,
               COALESCE(d.full_name, '') as driver_name
        FROM reminders r
        LEFT JOIN vehicles v ON r.vehicle_id = v.id
        LEFT JOIN drivers d ON r.driver_id = d.id
        WHERE r.status = 'pending' AND r.reminder_date <= CURDATE()
        ORDER BY r.reminder_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении ожидающих напоминаний: {e}")
    
    def get_upcoming_reminders(self, days: int = 7) -> List[Dict[str, Any]]:
        """Получает список предстоящих напоминаний"""
        query = """
        SELECT r.*, 
               COALESCE(v.brand, '') as vehicle_brand,
               COALESCE(v.model, '') as vehicle_model,
               COALESCE(v.license_plate, '') as vehicle_plate,
               COALESCE(d.full_name, '') as driver_name
        FROM reminders r
        LEFT JOIN vehicles v ON r.vehicle_id = v.id
        LEFT JOIN drivers d ON r.driver_id = d.id
        WHERE r.status = 'pending' 
        AND r.reminder_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL %s DAY)
        ORDER BY r.reminder_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (days,))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при получении предстоящих напоминаний: {e}")
    
    def mark_reminder_completed(self, reminder_id: int) -> bool:
        """Отмечает напоминание как выполненное"""
        query = "UPDATE reminders SET status = 'completed' WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (reminder_id,))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при отметке напоминания как выполненного: {e}")
    
    def dismiss_reminder(self, reminder_id: int) -> bool:
        """Отклоняет напоминание"""
        query = "UPDATE reminders SET status = 'dismissed' WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (reminder_id,))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при отклонении напоминания: {e}")
    
    def auto_create_inspection_reminders(self):
        """Автоматически создает напоминания о техосмотре"""
        from src.controllers.inspection_controller import InspectionController
        inspection_ctrl = InspectionController()
        upcoming = inspection_ctrl.get_upcoming_inspections(REMINDER_SETTINGS['inspection_days_before'])
        
        for inspection in upcoming:
            self.create_reminder(
                vehicle_id=inspection['vehicle_id'],
                driver_id=None,
                reminder_type='inspection',
                reminder_date=inspection['next_inspection_date'] - timedelta(days=REMINDER_SETTINGS['inspection_days_before']),
                description=f"Техосмотр для {inspection['brand']} {inspection['model']} ({inspection['license_plate']})"
            )
    
    def auto_create_insurance_reminders(self):
        """Автоматически создает напоминания о страховке"""
        from src.controllers.insurance_controller import InsuranceController
        insurance_ctrl = InsuranceController()
        expiring = insurance_ctrl.get_expiring_insurances(REMINDER_SETTINGS['insurance_days_before'])
        
        for insurance in expiring:
            self.create_reminder(
                vehicle_id=insurance['vehicle_id'],
                driver_id=None,
                reminder_type='insurance',
                reminder_date=insurance['end_date'] - timedelta(days=REMINDER_SETTINGS['insurance_days_before']),
                description=f"Страховка для {insurance['brand']} {insurance['model']} ({insurance['license_plate']})"
            )
    
    def auto_create_license_reminders(self):
        """Автоматически создает напоминания об истечении лицензии"""
        query = """
        SELECT id, full_name, license_expiry
        FROM drivers
        WHERE license_expiry BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL %s DAY)
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (REMINDER_SETTINGS['license_expiry_days_before'],))
            drivers = cursor.fetchall()
            
            for driver in drivers:
                self.create_reminder(
                    vehicle_id=None,
                    driver_id=driver['id'],
                    reminder_type='license_expiry',
                    reminder_date=driver['license_expiry'] - timedelta(days=REMINDER_SETTINGS['license_expiry_days_before']),
                    description=f"Истечение водительской лицензии для {driver['full_name']}"
                )
        except Exception as e:
            raise Exception(f"Ошибка при создании напоминаний о лицензиях: {e}")
