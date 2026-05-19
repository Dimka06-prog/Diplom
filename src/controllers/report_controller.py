"""
Контроллер для генерации отчетов
"""

from typing import List, Dict, Any
from datetime import date, timedelta
from src.utils.db_connection import get_db_connection


class ReportController:
    """Контроллер для генерации отчетов"""
    
    def __init__(self):
        self.db = get_db_connection()
    
    def get_mileage_report(self, vehicle_id: int, start_date: date, end_date: date) -> List[Dict[str, Any]]:
        """Генерирует отчет по пробегу ТС за период"""
        query = """
        SELECT mr.*, d.full_name as driver_name, v.brand, v.model, v.license_plate
        FROM mileage_records mr
        JOIN drivers d ON mr.driver_id = d.id
        JOIN vehicles v ON mr.vehicle_id = v.id
        WHERE mr.vehicle_id = %s AND mr.record_date BETWEEN %s AND %s
        ORDER BY mr.record_date ASC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (vehicle_id, start_date, end_date))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при генерации отчета по пробегу: {e}")
    
    def get_mileage_summary(self, start_date: date, end_date: date) -> List[Dict[str, Any]]:
        """Генерирует сводный отчет по пробегу всех ТС за период"""
        query = """
        SELECT 
            v.id,
            v.brand,
            v.model,
            v.license_plate,
            COUNT(mr.id) as record_count,
            SUM(mr.distance) as total_distance,
            MIN(mr.start_mileage) as min_mileage,
            MAX(mr.end_mileage) as max_mileage
        FROM vehicles v
        LEFT JOIN mileage_records mr ON v.id = mr.vehicle_id 
            AND mr.record_date BETWEEN %s AND %s
        GROUP BY v.id, v.brand, v.model, v.license_plate
        ORDER BY total_distance DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (start_date, end_date))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при генерации сводного отчета по пробегу: {e}")
    
    def get_fines_report(self, start_date: date, end_date: date) -> List[Dict[str, Any]]:
        """Генерирует отчет по штрафам за период"""
        query = """
        SELECT 
            f.id,
            f.fine_date,
            f.fine_number,
            f.amount,
            f.reason,
            f.status,
            COALESCE(d.full_name, 'Не указан') as driver_name,
            COALESCE(CONCAT(v.brand, ' ', v.model, ' (', v.license_plate, ')'), 'Не указано') as vehicle_info
        FROM fines f
        LEFT JOIN drivers d ON f.driver_id = d.id
        LEFT JOIN vehicles v ON f.vehicle_id = v.id
        WHERE f.fine_date BETWEEN %s AND %s
        ORDER BY f.fine_date DESC
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (start_date, end_date))
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при генерации отчета по штрафам: {e}")
    
    def get_driver_performance_report(self, driver_id: int, start_date: date, end_date: date) -> Dict[str, Any]:
        """Генерирует отчет о работе водителя за период"""
        query = """
        SELECT 
            d.id,
            d.full_name,
            COUNT(DISTINCT mr.id) as mileage_records,
            SUM(mr.distance) as total_distance,
            COUNT(DISTINCT f.id) as fines_count,
            SUM(CASE WHEN f.status = 'unpaid' THEN f.amount ELSE 0 END) as unpaid_fines,
            SUM(CASE WHEN f.status = 'paid' THEN f.amount ELSE 0 END) as paid_fines
        FROM drivers d
        LEFT JOIN mileage_records mr ON d.id = mr.driver_id 
            AND mr.record_date BETWEEN %s AND %s
        LEFT JOIN fines f ON d.id = f.driver_id 
            AND f.fine_date BETWEEN %s AND %s
        WHERE d.id = %s
        GROUP BY d.id, d.full_name
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (start_date, end_date, start_date, end_date, driver_id))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при генерации отчета о работе водителя: {e}")
    
    def get_vehicle_status_report(self) -> List[Dict[str, Any]]:
        """Генерирует отчет о статусе всех ТС"""
        query = """
        SELECT 
            v.id,
            v.brand,
            v.model,
            v.license_plate,
            v.mileage,
            v.status,
            v.purchase_date,
            COALESCE(d.full_name, 'Не назначен') as current_driver,
            COALESCE(ti.next_inspection_date, 'Нет данных') as next_inspection,
            COALESCE(ip.end_date, 'Нет данных') as insurance_expiry,
            CASE 
                WHEN ti.next_inspection_date < CURDATE() THEN 'Просрочен'
                WHEN ti.next_inspection_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY) THEN 'Скоро'
                ELSE 'В норме'
            END as inspection_status,
            CASE 
                WHEN ip.end_date < CURDATE() THEN 'Просрочена'
                WHEN ip.end_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY) THEN 'Скоро'
                ELSE 'В норме'
            END as insurance_status
        FROM vehicles v
        LEFT JOIN driver_vehicle_assignments dva ON v.id = dva.vehicle_id AND dva.status = 'active'
        LEFT JOIN drivers d ON dva.driver_id = d.id
        LEFT JOIN technical_inspections ti ON v.id = ti.vehicle_id 
            AND ti.id = (SELECT id FROM technical_inspections WHERE vehicle_id = v.id ORDER BY inspection_date DESC LIMIT 1)
        LEFT JOIN insurance_policies ip ON v.id = ip.vehicle_id 
            AND ip.status = 'active'
            AND ip.id = (SELECT id FROM insurance_policies WHERE vehicle_id = v.id AND status = 'active' ORDER BY start_date DESC LIMIT 1)
        ORDER BY v.brand, v.model
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            raise Exception(f"Ошибка при генерации отчета о статусе ТС: {e}")
    
    def get_summary_statistics(self) -> Dict[str, Any]:
        """Генерирует общую статистику по таксопарку"""
        query = """
        SELECT 
            (SELECT COUNT(*) FROM drivers WHERE status = 'active') as active_drivers,
            (SELECT COUNT(*) FROM vehicles WHERE status = 'available') as available_vehicles,
            (SELECT COUNT(*) FROM vehicles WHERE status = 'in_use') as in_use_vehicles,
            (SELECT COUNT(*) FROM vehicles WHERE status = 'maintenance') as maintenance_vehicles,
            (SELECT COUNT(*) FROM fines WHERE status = 'unpaid') as unpaid_fines,
            (SELECT SUM(amount) FROM fines WHERE status = 'unpaid') as unpaid_fines_amount,
            (SELECT COUNT(*) FROM technical_inspections WHERE next_inspection_date < CURDATE()) as expired_inspections,
            (SELECT COUNT(*) FROM insurance_policies WHERE status = 'active' AND end_date < CURDATE()) as expired_insurances
        """
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query)
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при генерации общей статистики: {e}")
