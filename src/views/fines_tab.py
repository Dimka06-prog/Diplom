"""
Вкладка управления штрафами
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLabel, QMessageBox, QDialog, QFormLayout, 
                             QComboBox, QDateEdit, QLineEdit, QTextEdit, QDoubleSpinBox)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.fine_controller import FineController
from src.controllers.driver_controller import DriverController
from src.controllers.vehicle_controller import VehicleController
from src.utils.auth import AuthManager
from src.utils.styles import get_table_style, get_button_style, get_input_style


class FinesTab(QWidget):
    """Вкладка для управления штрафами"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.fine_controller = FineController()
        self.driver_controller = DriverController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
        self.load_fines()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        
        # Панель кнопок
        top_panel = QHBoxLayout()
        
        self.add_button = QPushButton('Добавить штраф')
        self.add_button.clicked.connect(self.add_fine)
        
        self.mark_paid_button = QPushButton('Отметить оплаченным')
        self.mark_paid_button.clicked.connect(self.mark_fine_paid)
        
        self.refresh_button = QPushButton('Обновить')
        self.refresh_button.clicked.connect(self.load_fines)
        
        top_panel.addWidget(self.add_button)
        top_panel.addWidget(self.mark_paid_button)
        top_panel.addStretch()
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица штрафов
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(['ID', 'Дата', 'Номер', 'Сумма', 'Причина', 'Статус', 'Водитель/ТС'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_fines(self):
        """Загружает список штрафов"""
        try:
            fines = self.fine_controller.get_unpaid_fines()
            self.populate_table(fines)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке штрафов: {str(e)}')
    
    def populate_table(self, fines):
        """Заполняет таблицу штрафами"""
        self.table.setRowCount(0)
        
        for fine in fines:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(fine['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(str(fine['fine_date'])))
            self.table.setItem(row, 2, QTableWidgetItem(fine['fine_number']))
            self.table.setItem(row, 3, QTableWidgetItem(str(fine['amount'])))
            self.table.setItem(row, 4, QTableWidgetItem(fine['reason']))
            self.table.setItem(row, 5, QTableWidgetItem(fine['status']))
            self.table.setItem(row, 6, QTableWidgetItem(f"{fine['driver_name']} / {fine['vehicle_info']}"))
    
    def add_fine(self):
        """Открывает диалог добавления штрафа"""
        dialog = FineDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_fines()
    
    def mark_fine_paid(self):
        """Отмечает штраф как оплаченный"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите штраф для оплаты')
            return
        
        fine_id = int(self.table.item(selected_row, 0).text())
        
        reply = QMessageBox.question(self, 'Подтверждение', 
                                     'Вы уверены, что хотите отметить штраф как оплаченный?',
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                self.fine_controller.mark_fine_as_paid(fine_id, date.today())
                QMessageBox.information(self, 'Успех', 'Штраф отмечен как оплаченный')
                self.load_fines()
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка при оплате штрафа: {str(e)}')


class FineDialog(QDialog):
    """Диалог для добавления штрафа"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.fine_controller = FineController()
        self.driver_controller = DriverController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить штраф')
        self.setFixedSize(500, 450)
        
        layout = QFormLayout()
        
        self.driver_combo = QComboBox()
        self.driver_combo.addItem('Не указан', None)
        self.vehicle_combo = QComboBox()
        self.vehicle_combo.addItem('Не указано', None)
        self.fine_date_input = QDateEdit()
        self.fine_date_input.setCalendarPopup(True)
        self.fine_date_input.setDate(date.today())
        self.fine_number_input = QLineEdit()
        self.amount_input = QDoubleSpinBox()
        self.amount_input.setRange(0, 1000000)
        self.amount_input.setValue(0)
        self.reason_input = QTextEdit()
        self.reason_input.setMaximumHeight(80)
        self.gibdd_reference_input = QLineEdit()
        
        # Загружаем водителей
        try:
            drivers = self.driver_controller.get_all_drivers()
            for driver in drivers:
                self.driver_combo.addItem(driver.full_name, driver.id)
        except Exception as e:
            pass
        
        # Загружаем ТС
        try:
            vehicles = self.vehicle_controller.get_all_vehicles()
            for vehicle in vehicles:
                self.vehicle_combo.addItem(f"{vehicle.brand} {vehicle.model} ({vehicle.license_plate})", vehicle.id)
        except Exception as e:
            pass
        
        layout.addRow('Водитель:', self.driver_combo)
        layout.addRow('Транспортное средство:', self.vehicle_combo)
        layout.addRow('Дата штрафа:', self.fine_date_input)
        layout.addRow('Номер постановления:', self.fine_number_input)
        layout.addRow('Сумма (руб):', self.amount_input)
        layout.addRow('Причина:', self.reason_input)
        layout.addRow('Референс ГИБДД:', self.gibdd_reference_input)
        
        buttons_layout = QHBoxLayout()
        save_button = QPushButton('Сохранить')
        save_button.clicked.connect(self.save_fine)
        cancel_button = QPushButton('Отмена')
        cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(save_button)
        buttons_layout.addWidget(cancel_button)
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(buttons_layout)
        
        self.setLayout(main_layout)
    
    def save_fine(self):
        """Сохраняет штраф"""
        driver_id = self.driver_combo.currentData()
        vehicle_id = self.vehicle_combo.currentData()
        fine_date = self.fine_date_input.date().toPyDate()
        fine_number = self.fine_number_input.text().strip()
        amount = self.amount_input.value()
        reason = self.reason_input.toPlainText().strip()
        gibdd_reference = self.gibdd_reference_input.text().strip()
        
        if not fine_number or not reason:
            QMessageBox.warning(self, 'Ошибка', 'Заполните обязательные поля')
            return
        
        try:
            self.fine_controller.create_fine(
                driver_id, vehicle_id, fine_date, fine_number, 
                amount, reason, gibdd_reference
            )
            QMessageBox.information(self, 'Успех', 'Штраф успешно добавлен')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при добавлении штрафа: {str(e)}')
