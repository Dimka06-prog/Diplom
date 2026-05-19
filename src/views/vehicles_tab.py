"""
Вкладка управления транспортными средствами
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLineEdit, QLabel, QMessageBox, QDialog, QFormLayout, 
                             QComboBox, QDateEdit, QSpinBox)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.vehicle_controller import VehicleController
from src.utils.auth import AuthManager
from src.utils.styles import get_table_style, get_button_style, get_input_style


class VehiclesTab(QWidget):
    """Вкладка для управления транспортными средствами"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.vehicle_controller = VehicleController()
        self.init_ui()
        self.load_vehicles()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Панель поиска и кнопок
        top_panel = QHBoxLayout()
        
        search_label = QLabel('🔍 Поиск:')
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText('Марка, модель, VIN или госномер')
        self.search_input.setStyleSheet(get_input_style())
        self.search_input.textChanged.connect(self.search_vehicles)
        
        self.add_button = QPushButton('➕ Добавить')
        self.add_button.clicked.connect(self.add_vehicle)
        self.add_button.setStyleSheet(get_button_style('success'))
        
        self.edit_button = QPushButton('✏️ Редактировать')
        self.edit_button.clicked.connect(self.edit_vehicle)
        self.edit_button.setStyleSheet(get_button_style('secondary'))
        
        self.delete_button = QPushButton('🗑️ Удалить')
        self.delete_button.clicked.connect(self.delete_vehicle)
        self.delete_button.setStyleSheet(get_button_style('danger'))
        
        self.refresh_button = QPushButton('🔄 Обновить')
        self.refresh_button.clicked.connect(self.load_vehicles)
        self.refresh_button.setStyleSheet(get_button_style('primary'))
        
        top_panel.addWidget(search_label)
        top_panel.addWidget(self.search_input)
        top_panel.addStretch()
        top_panel.addWidget(self.add_button)
        top_panel.addWidget(self.edit_button)
        top_panel.addWidget(self.delete_button)
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица ТС
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(['ID', 'Марка', 'Модель', 'VIN', 'Госномер', 'Статус'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setStyleSheet(get_table_style())
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_vehicles(self):
        """Загружает список ТС"""
        try:
            vehicles = self.vehicle_controller.get_all_vehicles()
            self.populate_table(vehicles)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке ТС: {str(e)}')
    
    def populate_table(self, vehicles):
        """Заполняет таблицу ТС"""
        self.table.setRowCount(0)
        
        for vehicle in vehicles:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(vehicle.id)))
            self.table.setItem(row, 1, QTableWidgetItem(vehicle.brand))
            self.table.setItem(row, 2, QTableWidgetItem(vehicle.model))
            self.table.setItem(row, 3, QTableWidgetItem(vehicle.vin))
            self.table.setItem(row, 4, QTableWidgetItem(vehicle.license_plate))
            self.table.setItem(row, 5, QTableWidgetItem(vehicle.status))
    
    def search_vehicles(self):
        """Ищет ТС"""
        search_term = self.search_input.text().strip()
        if search_term:
            try:
                vehicles = self.vehicle_controller.search_vehicles(search_term)
                self.populate_table(vehicles)
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка при поиске: {str(e)}')
        else:
            self.load_vehicles()
    
    def add_vehicle(self):
        """Открывает диалог добавления ТС"""
        dialog = VehicleDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_vehicles()
    
    def edit_vehicle(self):
        """Открывает диалог редактирования ТС"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите ТС для редактирования')
            return
        
        vehicle_id = int(self.table.item(selected_row, 0).text())
        try:
            vehicle = self.vehicle_controller.get_vehicle_by_id(vehicle_id)
            if vehicle:
                dialog = VehicleDialog(self, vehicle)
                if dialog.exec_() == QDialog.Accepted:
                    self.load_vehicles()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке ТС: {str(e)}')
    
    def delete_vehicle(self):
        """Удаляет выбранное ТС"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите ТС для удаления')
            return
        
        vehicle_id = int(self.table.item(selected_row, 0).text())
        vehicle_info = f"{self.table.item(selected_row, 1).text()} {self.table.item(selected_row, 2).text()}"
        
        reply = QMessageBox.question(self, 'Подтверждение', 
                                     f'Вы уверены, что хотите удалить ТС {vehicle_info}?',
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                self.vehicle_controller.delete_vehicle(vehicle_id)
                QMessageBox.information(self, 'Успех', 'ТС успешно удалено')
                self.load_vehicles()
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка при удалении ТС: {str(e)}')


class VehicleDialog(QDialog):
    """Диалог для добавления/редактирования ТС"""
    
    def __init__(self, parent, vehicle=None):
        super().__init__(parent)
        self.vehicle = vehicle
        self.vehicle_controller = VehicleController()
        self.init_ui()
        
        if vehicle:
            self.fill_fields()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить ТС' if not self.vehicle else 'Редактировать ТС')
        self.setFixedSize(450, 400)
        
        layout = QFormLayout()
        
        self.brand_input = QLineEdit()
        self.model_input = QLineEdit()
        self.vin_input = QLineEdit()
        self.license_plate_input = QLineEdit()
        self.year_input = QSpinBox()
        self.year_input.setRange(1990, 2030)
        self.year_input.setValue(2024)
        self.mileage_input = QSpinBox()
        self.mileage_input.setRange(0, 1000000)
        self.status_combo = QComboBox()
        self.status_combo.addItems(['available', 'in_use', 'maintenance', 'retired'])
        self.purchase_date_input = QDateEdit()
        self.purchase_date_input.setCalendarPopup(True)
        self.purchase_date_input.setDate(date.today())
        
        layout.addRow('Марка:', self.brand_input)
        layout.addRow('Модель:', self.model_input)
        layout.addRow('VIN:', self.vin_input)
        layout.addRow('Госномер:', self.license_plate_input)
        layout.addRow('Год:', self.year_input)
        layout.addRow('Пробег (км):', self.mileage_input)
        layout.addRow('Статус:', self.status_combo)
        layout.addRow('Дата покупки:', self.purchase_date_input)
        
        buttons_layout = QHBoxLayout()
        save_button = QPushButton('Сохранить')
        save_button.clicked.connect(self.save_vehicle)
        cancel_button = QPushButton('Отмена')
        cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(save_button)
        buttons_layout.addWidget(cancel_button)
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(buttons_layout)
        
        self.setLayout(main_layout)
    
    def fill_fields(self):
        """Заполняет поля данными ТС"""
        self.brand_input.setText(self.vehicle.brand)
        self.model_input.setText(self.vehicle.model)
        self.vin_input.setText(self.vehicle.vin)
        self.license_plate_input.setText(self.vehicle.license_plate)
        self.year_input.setValue(self.vehicle.year)
        self.mileage_input.setValue(self.vehicle.mileage)
        self.status_combo.setCurrentText(self.vehicle.status)
        if self.vehicle.purchase_date:
            self.purchase_date_input.setDate(self.vehicle.purchase_date)
    
    def save_vehicle(self):
        """Сохраняет ТС"""
        from src.models.vehicle import Vehicle
        
        brand = self.brand_input.text().strip()
        model = self.model_input.text().strip()
        vin = self.vin_input.text().strip()
        license_plate = self.license_plate_input.text().strip()
        
        if not brand or not model or not vin or not license_plate:
            QMessageBox.warning(self, 'Ошибка', 'Заполните обязательные поля')
            return
        
        try:
            if self.vehicle:
                # Редактирование
                self.vehicle.brand = brand
                self.vehicle.model = model
                self.vehicle.vin = vin
                self.vehicle.license_plate = license_plate
                self.vehicle.year = self.year_input.value()
                self.vehicle.mileage = self.mileage_input.value()
                self.vehicle.status = self.status_combo.currentText()
                
                self.vehicle_controller.update_vehicle(self.vehicle)
            else:
                # Создание
                vehicle = Vehicle(
                    brand=brand,
                    model=model,
                    vin=vin,
                    license_plate=license_plate,
                    year=self.year_input.value(),
                    mileage=self.mileage_input.value(),
                    status=self.status_combo.currentText(),
                    purchase_date=self.purchase_date_input.date().toPyDate()
                )
                self.vehicle_controller.create_vehicle(vehicle)
            
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при сохранении: {str(e)}')
