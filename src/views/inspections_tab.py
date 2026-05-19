"""
Вкладка управления техосмотрами
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QTableWidget, QTableWidgetItem, QHeaderView, 
                             QLabel, QMessageBox, QDialog, QFormLayout, 
                             QComboBox, QDateEdit, QTextEdit)
from PyQt5.QtCore import Qt
from datetime import date
from src.controllers.inspection_controller import InspectionController
from src.controllers.vehicle_controller import VehicleController
from src.utils.auth import AuthManager
from src.utils.styles import get_table_style, get_button_style, get_input_style


class InspectionsTab(QWidget):
    """Вкладка для управления техосмотрами"""
    
    def __init__(self, auth_manager):
        super().__init__()
        self.auth_manager = auth_manager
        self.inspection_controller = InspectionController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
        self.load_inspections()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setSpacing(10)
        
        # Панель кнопок
        top_panel = QHBoxLayout()
        
        self.add_button = QPushButton('🔧 Добавить техосмотр')
        self.add_button.clicked.connect(self.add_inspection)
        self.add_button.setStyleSheet(get_button_style('success'))
        
        self.refresh_button = QPushButton('🔄 Обновить')
        self.refresh_button.clicked.connect(self.load_inspections)
        self.refresh_button.setStyleSheet(get_button_style('primary'))
        
        top_panel.addWidget(self.add_button)
        top_panel.addStretch()
        top_panel.addWidget(self.refresh_button)
        
        layout.addLayout(top_panel)
        
        # Таблица техосмотров
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(['ID', 'ТС', 'Госномер', 'Дата осмотра', 'Следующий осмотр', 'Результат', 'Инспектор'])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setStyleSheet(get_table_style())
        layout.addWidget(self.table)
        
        self.setLayout(layout)
    
    def load_inspections(self):
        """Загружает список техосмотров"""
        try:
            # Загружаем последние техосмотры для всех ТС
            query = """
            SELECT ti.*, v.brand, v.model, v.license_plate
            FROM technical_inspections ti
            JOIN vehicles v ON ti.vehicle_id = v.id
            WHERE ti.id IN (
                SELECT MAX(id) FROM technical_inspections GROUP BY vehicle_id
            )
            ORDER BY ti.next_inspection_date ASC
            """
            from src.utils.db_connection import get_db_connection
            db = get_db_connection()
            cursor = db.get_cursor()
            cursor.execute(query)
            inspections = cursor.fetchall()
            self.populate_table(inspections)
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при загрузке техосмотров: {str(e)}')
    
    def populate_table(self, inspections):
        """Заполняет таблицу техосмотрами"""
        self.table.setRowCount(0)
        
        for inspection in inspections:
            row = self.table.rowCount()
            self.table.insertRow(row)
            
            self.table.setItem(row, 0, QTableWidgetItem(str(inspection['id'])))
            self.table.setItem(row, 1, QTableWidgetItem(f"{inspection['brand']} {inspection['model']}"))
            self.table.setItem(row, 2, QTableWidgetItem(inspection['license_plate']))
            self.table.setItem(row, 3, QTableWidgetItem(str(inspection['inspection_date'])))
            self.table.setItem(row, 4, QTableWidgetItem(str(inspection['next_inspection_date'])))
            self.table.setItem(row, 5, QTableWidgetItem(inspection['result']))
            self.table.setItem(row, 6, QTableWidgetItem(inspection['inspector_name'] or ''))
    
    def add_inspection(self):
        """Открывает диалог добавления техосмотра"""
        dialog = InspectionDialog(self)
        if dialog.exec_() == QDialog.Accepted:
            self.load_inspections()


class InspectionDialog(QDialog):
    """Диалог для добавления техосмотра"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self.inspection_controller = InspectionController()
        self.vehicle_controller = VehicleController()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить техосмотр')
        self.setFixedSize(500, 400)
        
        layout = QFormLayout()
        
        self.vehicle_combo = QComboBox()
        self.inspection_date_input = QDateEdit()
        self.inspection_date_input.setCalendarPopup(True)
        self.inspection_date_input.setDate(date.today())
        self.next_inspection_date_input = QDateEdit()
        self.next_inspection_date_input.setCalendarPopup(True)
        self.next_inspection_date_input.setDate(date.today())
        self.result_combo = QComboBox()
        self.result_combo.addItems(['passed', 'failed', 'conditional'])
        self.inspector_input = QTextEdit()
        self.inspector_input.setMaximumHeight(60)
        self.notes_input = QTextEdit()
        self.notes_input.setMaximumHeight(80)
        
        # Загружаем ТС
        try:
            vehicles = self.vehicle_controller.get_all_vehicles()
            for vehicle in vehicles:
                self.vehicle_combo.addItem(f"{vehicle.brand} {vehicle.model} ({vehicle.license_plate})", vehicle.id)
        except Exception as e:
            pass
        
        layout.addRow('Транспортное средство:', self.vehicle_combo)
        layout.addRow('Дата осмотра:', self.inspection_date_input)
        layout.addRow('Дата следующего осмотра:', self.next_inspection_date_input)
        layout.addRow('Результат:', self.result_combo)
        layout.addRow('Инспектор:', self.inspector_input)
        layout.addRow('Примечания:', self.notes_input)
        
        buttons_layout = QHBoxLayout()
        save_button = QPushButton('Сохранить')
        save_button.clicked.connect(self.save_inspection)
        cancel_button = QPushButton('Отмена')
        cancel_button.clicked.connect(self.reject)
        
        buttons_layout.addWidget(save_button)
        buttons_layout.addWidget(cancel_button)
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(buttons_layout)
        
        self.setLayout(main_layout)
    
    def save_inspection(self):
        """Сохраняет техосмотр"""
        if self.vehicle_combo.count() == 0:
            QMessageBox.warning(self, 'Ошибка', 'Нет доступных ТС')
            return
        
        vehicle_id = self.vehicle_combo.currentData()
        inspection_date = self.inspection_date_input.date().toPyDate()
        next_inspection_date = self.next_inspection_date_input.date().toPyDate()
        result = self.result_combo.currentText()
        inspector_name = self.inspector_input.toPlainText().strip()
        notes = self.notes_input.toPlainText().strip()
        
        try:
            self.inspection_controller.create_inspection(
                vehicle_id, inspection_date, next_inspection_date, 
                result, inspector_name, notes
            )
            QMessageBox.information(self, 'Успех', 'Техосмотр успешно добавлен')
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при добавлении техосмотра: {str(e)}')
