"""
Диалог для генерации отчета по пробегу
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, 
                             QComboBox, QDateEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QLabel, QMessageBox)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.report_controller import ReportController
from src.controllers.vehicle_controller import VehicleController


class MileageReportDialog(QDialog):
    """Диалог для генерации отчета по пробегу"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.report_controller = ReportController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Отчет по пробегу')
        self.setFixedSize(900, 600)
        
        layout = QVBoxLayout()
        
        # Панель фильтров
        filter_layout = QFormLayout()
        
        self.vehicle_combo = QComboBox()
        self.vehicle_combo.addItem('Все ТС', None)
        
        # Загружаем ТС
        try:
            vehicles = self.vehicle_controller.get_all_vehicles()
            for vehicle in vehicles:
                self.vehicle_combo.addItem(
                    f"{vehicle.brand} {vehicle.model} ({vehicle.license_plate})", 
                    vehicle.id
                )
        except Exception as e:
            pass
        
        self.start_date_input = QDateEdit()
        self.start_date_input.setCalendarPopup(True)
        self.start_date_input.setDate(date.today().replace(day=1))
        
        self.end_date_input = QDateEdit()
        self.end_date_input.setCalendarPopup(True)
        self.end_date_input.setDate(date.today())
        
        filter_layout.addRow('Транспортное средство:', self.vehicle_combo)
        filter_layout.addRow('Начальная дата:', self.start_date_input)
        filter_layout.addRow('Конечная дата:', self.end_date_input)
        
        layout.addLayout(filter_layout)
        
        # Кнопка генерации
        generate_button = QPushButton('Сгенерировать отчет')
        generate_button.clicked.connect(self.generate_report)
        layout.addWidget(generate_button)
        
        # Таблица результатов
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(['ТС', 'Госномер', 'Водитель', 'Дата', 'Начальный пробег', 'Конечный пробег', 'Расстояние'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def generate_report(self):
        """Генерирует отчет"""
        vehicle_id = self.vehicle_combo.currentData()
        start_date = self.start_date_input.date().toPyDate()
        end_date = self.end_date_input.date().toPyDate()
        
        try:
            if vehicle_id:
                # Отчет по конкретному ТС
                data = self.report_controller.get_mileage_report(vehicle_id, start_date, end_date)
                self.populate_vehicle_report(data)
            else:
                # Сводный отчет по всем ТС
                data = self.report_controller.get_mileage_summary(start_date, end_date)
                self.populate_summary_report(data)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при генерации отчета: {str(e)}')
    
    def populate_vehicle_report(self, data):
        """Заполняет таблицу отчетом по ТС"""
        self.table.setRowCount(0)
        
        for record in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(f"{record['brand']} {record['model']}"))
            self.table.setItem(row, 1, QTableWidgetItem(record['license_plate']))
            self.table.setItem(row, 2, QTableWidgetItem(record['driver_name']))
            self.table.setItem(row, 3, QTableWidgetItem(str(record['record_date'])))
            self.table.setItem(row, 4, QTableWidgetItem(str(record['start_mileage'])))
            self.table.setItem(row, 5, QTableWidgetItem(str(record['end_mileage'])))
            self.table.setItem(row, 6, QTableWidgetItem(str(record['distance'])))
    
    def populate_summary_report(self, data):
        """Заполняет таблицу сводным отчетом"""
        self.table.setRowCount(0)
        
        for record in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(f"{record['brand']} {record['model']}"))
            self.table.setItem(row, 1, QTableWidgetItem(record['license_plate']))
            self.table.setItem(row, 2, QTableWidgetItem(str(record['record_count'])))
            self.table.setItem(row, 3, QTableWidgetItem(str(record['total_distance'] or 0)))
            self.table.setItem(row, 4, QTableWidgetItem(str(record['min_mileage'] or 0)))
            self.table.setItem(row, 5, QTableWidgetItem(str(record['max_mileage'] or 0)))
            self.table.setItem(row, 6, QTableWidgetItem(''))
