"""
Диалог для генерации отчета по штрафам
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, 
                             QDateEdit, QPushButton, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QLabel, QMessageBox)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.report_controller import ReportController


class FinesReportDialog(QDialog):
    """Диалог для генерации отчета по штрафам"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.report_controller = ReportController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Отчет по штрафам')
        self.setFixedSize(1000, 600)
        
        layout = QVBoxLayout()
        
        # Панель фильтров
        filter_layout = QFormLayout()
        
        self.start_date_input = QDateEdit()
        self.start_date_input.setCalendarPopup(True)
        self.start_date_input.setDate(date.today().replace(day=1))
        
        self.end_date_input = QDateEdit()
        self.end_date_input.setCalendarPopup(True)
        self.end_date_input.setDate(date.today())
        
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
        self.table.setHorizontalHeaderLabels(['Дата', 'Номер', 'Сумма', 'Причина', 'Статус', 'Водитель', 'ТС'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)
        
        # Итоговая сумма
        self.total_label = QLabel('Итого: 0 руб')
        self.total_label.setStyleSheet('font-size: 14px; font-weight: bold;')
        layout.addWidget(self.total_label)
        
        self.setLayout(layout)
    
    def generate_report(self):
        """Генерирует отчет"""
        start_date = self.start_date_input.date().toPyDate()
        end_date = self.end_date_input.date().toPyDate()
        
        try:
            data = self.report_controller.get_fines_report(start_date, end_date)
            self.populate_table(data)
            
            # Подсчитываем общую сумму
            total = sum(record['amount'] for record in data)
            self.total_label.setText(f'Итого: {total} руб')
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при генерации отчета: {str(e)}')
    
    def populate_table(self, data):
        """Заполняет таблицу данными"""
        self.table.setRowCount(0)
        
        for record in data:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(record['fine_date'])))
            self.table.setItem(row, 1, QTableWidgetItem(record['fine_number']))
            self.table.setItem(row, 2, QTableWidgetItem(str(record['amount'])))
            self.table.setItem(row, 3, QTableWidgetItem(record['reason']))
            self.table.setItem(row, 4, QTableWidgetItem(record['status']))
            self.table.setItem(row, 5, QTableWidgetItem(record['driver_name']))
            self.table.setItem(row, 6, QTableWidgetItem(record['vehicle_info']))
