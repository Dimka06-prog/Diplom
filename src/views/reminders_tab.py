"""
Вкладка управления напоминаниями
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLabel, QMessageBox)
from PyQt5.QtCore import Qt
from src.controllers.reminder_controller import ReminderController
from src.utils.auth import AuthManager


class RemindersTab(QWidget):
    """Вкладка для управления напоминаниями"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.reminder_controller = ReminderController()
        self.init_ui()
        self.load_reminders()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        
        # Панель кнопок
        top_panel = QHBoxLayout()
        
        self.mark_completed_button = QPushButton('Отметить выполненным')
        self.mark_completed_button.clicked.connect(self.mark_completed)
        
        self.dismiss_button = QPushButton('Отклонить')
        self.dismiss_button.clicked.connect(self.dismiss_reminder)
        
        self.refresh_button = QPushButton('Обновить')
        self.refresh_button.clicked.connect(self.load_reminders)
        
        top_panel.addWidget(self.mark_completed_button)
        top_panel.addWidget(self.dismiss_button)
        top_panel.addStretch()
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица напоминаний
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(['ID', 'Тип', 'Дата', 'Описание', 'ТС', 'Водитель'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_reminders(self):
        """Загружает список напоминаний"""
        try:
            reminders = self.reminder_controller.get_pending_reminders()
            self.populate_table(reminders)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке напоминаний: {str(e)}')
    
    def populate_table(self, reminders):
        """Заполняет таблицу напоминаниями"""
        self.table.setRowCount(0)
        
        for reminder in reminders:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(reminder['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(reminder['reminder_type']))
            self.table.setItem(row, 2, QTableWidgetItem(str(reminder['reminder_date'])))
            self.table.setItem(row, 3, QTableWidgetItem(reminder['description']))
            
            vehicle_info = f"{reminder['vehicle_brand']} {reminder['vehicle_model']} ({reminder['vehicle_plate']})" if reminder['vehicle_brand'] else 'Не указано'
            self.table.setItem(row, 4, QTableWidgetItem(vehicle_info))
            
            driver_info = reminder['driver_name'] if reminder['driver_name'] else 'Не указан'
            self.table.setItem(row, 5, QTableWidgetItem(driver_info))
    
    def mark_completed(self):
        """Отмечает напоминание как выполненное"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите напоминание')
            return
        
        reminder_id = int(self.table.item(selected_row, 0).text())
        
        try:
            self.reminder_controller.mark_reminder_completed(reminder_id)
            QMessageBox.information(self, 'Успех', 'Напоминание отмечено как выполненное')
            self.load_reminders()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка: {str(e)}')
    
    def dismiss_reminder(self):
        """Отклоняет напоминание"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите напоминание')
            return
        
        reminder_id = int(self.table.item(selected_row, 0).text())
        
        try:
            self.reminder_controller.dismiss_reminder(reminder_id)
            QMessageBox.information(self, 'Успех', 'Напоминание отклонено')
            self.load_reminders()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка: {str(e)}')
