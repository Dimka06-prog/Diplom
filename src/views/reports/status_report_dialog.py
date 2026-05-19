"""
Диалог для генерации отчета по статусу ТС
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QMessageBox)
from PyQt5.QtCore import Qt
from src.controllers.report_controller import ReportController


class StatusReportDialog(QDialog):
    """Диалог для генерации отчета по статусу ТС"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.report_controller = ReportController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Отчет по статусу транспортных средств')
        self.setFixedSize(1200, 700)
        
        layout = QVBoxLayout()
        
        # Кнопка генерации
        generate_button = QPushButton('Обновить отчет')
        generate_button.clicked.connect(self.generate_report)
        layout.addWidget(generate_button)
        
        # Таблица результатов
        self.table = QTableWidget()
        self.table.setColumnCount(11)
        self.table.setHorizontalHeaderLabels([
            'ТС', 'Госномер', 'Пробег', 'Статус', 'Водитель', 
            'Следующий ТО', 'Статус ТО', 'Окончание страховки', 'Статус страховки',
            'Дата покупки', 'ID'
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)
        
        self.setLayout(layout)
        
        # Автоматически генерируем отчет при открытии
        self.generate_report()
    
    def generate_report(self):
        """Генерирует отчет"""
        try:
            data = self.report_controller.get_vehicle_status_report()
            self.populate_table(data)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при генерации отчета: {str(e)}')
    
    def populate_table(self, data):
        """Заполняет таблицу данными"""
        self.table.setRowCount(0)
        
        for record in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(f"{record['brand']} {record['model']}"))
            self.table.setItem(row, 1, QTableWidgetItem(record['license_plate']))
            self.table.setItem(row, 2, QTableWidgetItem(str(record['mileage'])))
            self.table.setItem(row, 3, QTableWidgetItem(record['status']))
            self.table.setItem(row, 4, QTableWidgetItem(record['current_driver']))
            self.table.setItem(row, 5, QTableWidgetItem(str(record['next_inspection'])))
            
            # Подсветка статуса ТО
            inspection_item = QTableWidgetItem(record['inspection_status'])
            if record['inspection_status'] == 'Просрочен':
                inspection_item.setBackground(Qt.red)
            elif record['inspection_status'] == 'Скоро':
                inspection_item.setBackground(Qt.yellow)
            self.table.setItem(row, 6, inspection_item)
            
            self.table.setItem(row, 7, QTableWidgetItem(str(record['insurance_expiry'])))
            
            # Подсветка статуса страховки
            insurance_item = QTableWidgetItem(record['insurance_status'])
            if record['insurance_status'] == 'Просрочена':
                insurance_item.setBackground(Qt.red)
            elif record['insurance_status'] == 'Скоро':
                insurance_item.setBackground(Qt.yellow)
            self.table.setItem(row, 8, insurance_item)
            
            self.table.setItem(row, 9, QTableWidgetItem(str(record['purchase_date'])))
            self.table.setItem(row, 10, QTableWidgetItem(str(record['id'])))
