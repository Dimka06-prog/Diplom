"""
Вкладка управления назначениями водителей на ТС
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLabel, QMessageBox, QDialog, QFormLayout, 
                             QComboBox, QDateEdit)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.assignment_controller import AssignmentController
from src.controllers.driver_controller import DriverController
from src.controllers.vehicle_controller import VehicleController
from src.utils.auth import AuthManager
from src.utils.styles import get_table_style, get_button_style, get_input_style


class AssignmentsTab(QWidget):
    """Вкладка для управления назначениями"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.assignment_controller = AssignmentController()
        self.driver_controller = DriverController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
        self.load_assignments()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Панель кнопок
        top_panel = QHBoxLayout()
        
        self.assign_button = QPushButton('🚗 Назначить ТС')
        self.assign_button.clicked.connect(self.assign_vehicle)
        self.assign_button.setStyleSheet(get_button_style('success'))
        
        self.return_button = QPushButton('↩️ Вернуть ТС')
        self.return_button.clicked.connect(self.return_vehicle)
        self.return_button.setStyleSheet(get_button_style('warning'))
        
        self.refresh_button = QPushButton('🔄 Обновить')
        self.refresh_button.clicked.connect(self.load_assignments)
        self.refresh_button.setStyleSheet(get_button_style('primary'))
        
        top_panel.addWidget(self.assign_button)
        top_panel.addWidget(self.return_button)
        top_panel.addStretch()
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица назначений
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(['ID', 'Водитель', 'ТС', 'Госномер', 'Дата назначения', 'Статус'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setStyleSheet(get_table_style())
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_assignments(self):
        """Загружает список назначений"""
        try:
            assignments = self.assignment_controller.get_active_assignments()
            self.populate_table(assignments)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке назначений: {str(e)}')
    
    def populate_table(self, assignments):
        """Заполняет таблицу назначениями"""
        self.table.setRowCount(0)
        
        for assignment in assignments:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(assignment['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(assignment['driver_name']))
            self.table.setItem(row, 2, QTableWidgetItem(f"{assignment['brand']} {assignment['model']}"))
            self.table.setItem(row, 3, QTableWidgetItem(assignment['license_plate']))
            self.table.setItem(row, 4, QTableWidgetItem(str(assignment['assigned_date'])))
            self.table.setItem(row, 5, QTableWidgetItem(assignment['status']))
    
    def assign_vehicle(self):
        """Открывает диалог назначения ТС"""
        dialog = AssignmentDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_assignments()
    
    def return_vehicle(self):
        """Возвращает ТС от водителя"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите назначение для возврата')
            return
        
        assignment_id = int(self.table.item(selected_row, 0).text())
        
        reply = QMessageBox.question(self, 'Подтверждение', 
                                     'Вы уверены, что хотите вернуть ТС?',
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                self.assignment_controller.return_vehicle(assignment_id, date.today())
                QMessageBox.information(self, 'Успех', 'ТС успешно возвращено')
                self.load_assignments()
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка при возврате ТС: {str(e)}')


class AssignmentDialog(QDialog):
    """Диалог для назначения ТС водителю"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.assignment_controller = AssignmentController()
        self.driver_controller = DriverController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Назначить ТС водителю')
        self.setFixedSize(400, 250)
        
        layout = QFormLayout()
        
        self.driver_combo = QComboBox()
        self.vehicle_combo = QComboBox()
        self.assigned_date_input = QDateEdit()
        self.assigned_date_input.setCalendarPopup(True)
        self.assigned_date_input.setDate(date.today())
        
        # Загружаем водителей
        try:
            drivers = self.driver_controller.get_drivers_by_status('active')
            for driver in drivers:
                self.driver_combo.addItem(driver.full_name, driver.id)
        except Exception as e:
            pass
        
        # Загружаем доступные ТС
        try:
            vehicles = self.vehicle_controller.get_vehicles_by_status('available')
            for vehicle in vehicles:
                self.vehicle_combo.addItem(f"{vehicle.brand} {vehicle.model} ({vehicle.license_plate})", vehicle.id)
        except Exception as e:
            pass
        
        layout.addRow('Водитель:', self.driver_combo)
        layout.addRow('Транспортное средство:', self.vehicle_combo)
        layout.addRow('Дата назначения:', self.assigned_date_input)
        
        buttons_layout = QHBoxLayout()
        save_button = QPushButton('Назначить')
        save_button.clicked.connect(self.save_assignment)
        cancel_button = QPushButton('Отмена')
        cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(save_button)
        buttons_layout.addWidget(cancel_button)
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(buttons_layout)
        
        self.setLayout(main_layout)
    
    def save_assignment(self):
        """Сохраняет назначение"""
        if self.driver_combo.count() == 0 or self.vehicle_combo.count() == 0:
            QMessageBox.warning(self, 'Ошибка', 'Нет доступных водителей или ТС')
            return
        
        driver_id = self.driver_combo.currentData()
        vehicle_id = self.vehicle_combo.currentData()
        assigned_date = self.assigned_date_input.date().toPyDate()
        
        try:
            self.assignment_controller.assign_vehicle_to_driver(driver_id, vehicle_id, assigned_date)
            
            # Обновляем статус ТС
            self.vehicle_controller.update_vehicle_status(vehicle_id, 'in_use')
            
            QMessageBox.information(self, 'Успех', 'ТС успешно назначено водителю')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при назначении: {str(e)}')
