"""
Вкладка управления водителями
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLineEdit, QLabel, QMessageBox, QDialog, QFormLayout, 
                             QComboBox, QDateEdit)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.driver_controller import DriverController
from src.utils.auth import AuthManager
from src.utils.styles import get_table_style, get_button_style, get_input_style


class DriversTab(QWidget):
    """Вкладка для управления водителями"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.driver_controller = DriverController()
        self.init_ui()
        self.load_drivers()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Панель поиска и кнопок
        top_panel = QHBoxLayout()
        
        search_label = QLabel('🔍 Поиск:')
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText('ФИО или номер лицензии')
        self.search_input.setStyleSheet(get_input_style())
        self.search_input.textChanged.connect(self.search_drivers)
        
        self.add_button = QPushButton('➕ Добавить')
        self.add_button.clicked.connect(self.add_driver)
        self.add_button.setStyleSheet(get_button_style('success'))
        
        self.edit_button = QPushButton('✏️ Редактировать')
        self.edit_button.clicked.connect(self.edit_driver)
        self.edit_button.setStyleSheet(get_button_style('secondary'))
        
        self.delete_button = QPushButton('🗑️ Удалить')
        self.delete_button.clicked.connect(self.delete_driver)
        self.delete_button.setStyleSheet(get_button_style('danger'))
        
        self.refresh_button = QPushButton('🔄 Обновить')
        self.refresh_button.clicked.connect(self.load_drivers)
        self.refresh_button.setStyleSheet(get_button_style('primary'))
        
        top_panel.addWidget(search_label)
        top_panel.addWidget(self.search_input)
        top_panel.addStretch()
        top_panel.addWidget(self.add_button)
        top_panel.addWidget(self.edit_button)
        top_panel.addWidget(self.delete_button)
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица водителей
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['ID', 'ФИО', 'Номер лицензии', 'Телефон', 'Статус'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setStyleSheet(get_table_style())
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_drivers(self):
        """Загружает список водителей"""
        try:
            drivers = self.driver_controller.get_all_drivers()
            self.populate_table(drivers)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке водителей: {str(e)}')
    
    def populate_table(self, drivers):
        """Заполняет таблицу водителями"""
        self.table.setRowCount(0)
        
        for driver in drivers:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(driver.id)))
            self.table.setItem(row, 1, QTableWidgetItem(driver.full_name))
            self.table.setItem(row, 2, QTableWidgetItem(driver.license_number))
            self.table.setItem(row, 3, QTableWidgetItem(driver.phone))
            self.table.setItem(row, 4, QTableWidgetItem(driver.status))
    
    def search_drivers(self):
        """Ищет водителей"""
        search_term = self.search_input.text().strip()
        if search_term:
            try:
                drivers = self.driver_controller.search_drivers(search_term)
                self.populate_table(drivers)
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка при поиске: {str(e)}')
        else:
            self.load_drivers()
    
    def add_driver(self):
        """Открывает диалог добавления водителя"""
        dialog = DriverDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_drivers()
    
    def edit_driver(self):
        """Открывает диалог редактирования водителя"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите водителя для редактирования')
            return
        
        driver_id = int(self.table.item(selected_row, 0).text())
        try:
            driver = self.driver_controller.get_driver_by_id(driver_id)
            if driver:
                dialog = DriverDialog(self, driver)
                if dialog.exec_() == QDialog.Accepted:
                    self.load_drivers()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке водителя: {str(e)}')
    
    def delete_driver(self):
        """Удаляет выбранного водителя"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите водителя для удаления')
            return
        
        driver_id = int(self.table.item(selected_row, 0).text())
        driver_name = self.table.item(selected_row, 1).text()
        
        reply = QMessageBox.question(self, 'Подтверждение', 
                                     f'Вы уверены, что хотите удалить водителя {driver_name}?',
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            try:
                self.driver_controller.delete_driver(driver_id)
                QMessageBox.information(self, 'Успех', 'Водитель успешно удален')
                self.load_drivers()
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка при удалении водителя: {str(e)}')


class DriverDialog(QDialog):
    """Диалог для добавления/редактирования водителя"""
    
    def __init__(self, parent, driver=None):
        super().__init__(parent)
        self.driver = driver
        self.driver_controller = DriverController()
        self.init_ui()
        
        if driver:
            self.fill_fields()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить водителя' if not self.driver else 'Редактировать водителя')
        self.setFixedSize(400, 350)
        
        layout = QFormLayout()
        
        self.full_name_input = QLineEdit()
        self.license_number_input = QLineEdit()
        self.license_expiry_input = QDateEdit()
        self.license_expiry_input.setCalendarPopup(True)
        self.license_expiry_input.setDate(date.today())
        self.phone_input = QLineEdit()
        self.address_input = QLineEdit()
        self.status_combo = QComboBox()
        self.status_combo.addItems(['active', 'inactive', 'on_leave'])
        
        layout.addRow('ФИО:', self.full_name_input)
        layout.addRow('Номер лицензии:', self.license_number_input)
        layout.addRow('Срок действия лицензии:', self.license_expiry_input)
        layout.addRow('Телефон:', self.phone_input)
        layout.addRow('Адрес:', self.address_input)
        layout.addRow('Статус:', self.status_combo)
        
        buttons_layout = QHBoxLayout()
        save_button = QPushButton('Сохранить')
        save_button.clicked.connect(self.save_driver)
        cancel_button = QPushButton('Отмена')
        cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(save_button)
        buttons_layout.addWidget(cancel_button)
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(buttons_layout)
        
        self.setLayout(main_layout)
    
    def fill_fields(self):
        """Заполняет поля данными водителя"""
        self.full_name_input.setText(self.driver.full_name)
        self.license_number_input.setText(self.driver.license_number)
        if self.driver.license_expiry:
            self.license_expiry_input.setDate(self.driver.license_expiry)
        self.phone_input.setText(self.driver.phone)
        self.address_input.setText(self.driver.address)
        self.status_combo.setCurrentText(self.driver.status)
    
    def save_driver(self):
        """Сохраняет водителя"""
        from src.models.driver import Driver
        
        full_name = self.full_name_input.text().strip()
        license_number = self.license_number_input.text().strip()
        
        if not full_name or not license_number:
            QMessageBox.warning(self, 'Ошибка', 'Заполните обязательные поля')
            return
        
        try:
            if self.driver:
                # Редактирование
                self.driver.full_name = full_name
                self.driver.license_number = license_number
                self.driver.license_expiry = self.license_expiry_input.date().toPyDate()
                self.driver.phone = self.phone_input.text().strip()
                self.driver.address = self.address_input.text().strip()
                self.driver.status = self.status_combo.currentText()
                
                self.driver_controller.update_driver(self.driver)
            else:
                # Создание
                driver = Driver(
                    full_name=full_name,
                    license_number=license_number,
                    license_expiry=self.license_expiry_input.date().toPyDate(),
                    phone=self.phone_input.text().strip(),
                    address=self.address_input.text().strip(),
                    status=self.status_combo.currentText(),
                    hire_date=date.today()
                )
                self.driver_controller.create_driver(driver)
            
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при сохранении: {str(e)}')
