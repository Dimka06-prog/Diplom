"""
Вкладка управления страховыми полисами
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLabel, QMessageBox, QDialog, QFormLayout, 
                             QComboBox, QDateEdit, QLineEdit, QDoubleSpinBox)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.insurance_controller import InsuranceController
from src.controllers.vehicle_controller import VehicleController
from src.utils.auth import AuthManager
from src.utils.styles import get_table_style, get_button_style, get_input_style


class InsuranceTab(QWidget):
    """Вкладка для управления страховками"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.insurance_controller = InsuranceController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
        self.load_insurances()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Панель кнопок
        top_panel = QHBoxLayout()
        
        self.add_button = QPushButton('🛡️ Добавить полис')
        self.add_button.clicked.connect(self.add_insurance)
        self.add_button.setStyleSheet(get_button_style('success'))
        
        self.refresh_button = QPushButton('🔄 Обновить')
        self.refresh_button.clicked.connect(self.load_insurances)
        self.refresh_button.setStyleSheet(get_button_style('primary'))
        
        top_panel.addWidget(self.add_button)
        top_panel.addStretch()
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица полисов
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(['ID', 'ТС', 'Госномер', 'Номер полиса', 'Компания', 'Тип', 'Дата окончания'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setStyleSheet(get_table_style())
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_insurances(self):
        """Загружает список полисов"""
        try:
            insurances = self.insurance_controller.get_active_insurances()
            self.populate_table(insurances)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке полисов: {str(e)}')
    
    def populate_table(self, insurances):
        """Заполняет таблицу полисами"""
        self.table.setRowCount(0)
        
        for insurance in insurances:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(insurance['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(f"{insurance['brand']} {insurance['model']}"))
            self.table.setItem(row, 2, QTableWidgetItem(insurance['license_plate']))
            self.table.setItem(row, 3, QTableWidgetItem(insurance['policy_number']))
            self.table.setItem(row, 4, QTableWidgetItem(insurance['insurance_company']))
            self.table.setItem(row, 5, QTableWidgetItem(insurance['policy_type']))
            self.table.setItem(row, 6, QTableWidgetItem(str(insurance['end_date'])))
    
    def add_insurance(self):
        """Открывает диалог добавления полиса"""
        dialog = InsuranceDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_insurances()


class InsuranceDialog(QDialog):
    """Диалог для добавления страхового полиса"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.insurance_controller = InsuranceController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить страховой полис')
        self.setFixedSize(450, 350)
        
        layout = QFormLayout()
        
        self.vehicle_combo = QComboBox()
        self.policy_number_input = QLineEdit()
        self.company_input = QLineEdit()
        self.policy_type_combo = QComboBox()
        self.policy_type_combo.addItems(['osago', 'kasko', 'other'])
        self.start_date_input = QDateEdit()
        self.start_date_input.setCalendarPopup(True)
        self.start_date_input.setDate(date.today())
        self.end_date_input = QDateEdit()
        self.end_date_input.setCalendarPopup(True)
        self.end_date_input.setDate(date.today())
        self.premium_input = QDoubleSpinBox()
        self.premium_input.setRange(0, 1000000)
        self.premium_input.setValue(0)
        
        # Загружаем ТС
        try:
            vehicles = self.vehicle_controller.get_all_vehicles()
            for vehicle in vehicles:
                self.vehicle_combo.addItem(f"{vehicle.brand} {vehicle.model} ({vehicle.license_plate})", vehicle.id)
        except Exception as e:
            pass
        
        layout.addRow('Транспортное средство:', self.vehicle_combo)
        layout.addRow('Номер полиса:', self.policy_number_input)
        layout.addRow('Страховая компания:', self.company_input)
        layout.addRow('Тип полиса:', self.policy_type_combo)
        layout.addRow('Дата начала:', self.start_date_input)
        layout.addRow('Дата окончания:', self.end_date_input)
        layout.addRow('Сумма взноса:', self.premium_input)
        
        buttons_layout = QHBoxLayout()
        save_button = QPushButton('Сохранить')
        save_button.clicked.connect(self.save_insurance)
        cancel_button = QPushButton('Отмена')
        cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(save_button)
        buttons_layout.addWidget(cancel_button)
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(buttons_layout)
        
        self.setLayout(main_layout)
    
    def save_insurance(self):
        """Сохраняет полис"""
        if self.vehicle_combo.count() == 0:
            QMessageBox.warning(self, 'Ошибка', 'Нет доступных ТС')
            return
        
        vehicle_id = self.vehicle_combo.currentData()
        policy_number = self.policy_number_input.text().strip()
        insurance_company = self.company_input.text().strip()
        policy_type = self.policy_type_combo.currentText()
        start_date = self.start_date_input.date().toPyDate()
        end_date = self.end_date_input.date().toPyDate()
        premium_amount = self.premium_input.value()
        
        if not policy_number or not insurance_company:
            QMessageBox.warning(self, 'Ошибка', 'Заполните обязательные поля')
            return
        
        try:
            self.insurance_controller.create_insurance(
                vehicle_id, policy_number, insurance_company, policy_type,
                start_date, end_date, premium_amount
            )
            QMessageBox.information(self, 'Успех', 'Полис успешно добавлен')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при добавлении полиса: {str(e)}')
