"""
Главное окно приложения
"""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QPushButton, QLabel, QMessageBox, QMenuBar, QMenu)
from PyQt5.QtCore import Qt
from src.utils.auth import AuthManager
from src.utils.styles import get_main_window_style, get_tab_widget_style


class MainWindow(QMainWindow):
    """Главное окно приложения"""
    
    def __init__(self, user, auth_manager):
        super().__init__()
        self.user = user
        self.auth_manager = auth_manager
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('🚗 Система учета водителей и транспортных средств')
        self.setGeometry(100, 100, 1300, 850)
        self.setStyleSheet(get_main_window_style())
        
        # Создаем меню
        self.create_menu()
        
        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.setSpacing(15)
        
        # Информация о пользователе
        user_info = QLabel(f'👤 Пользователь: {self.user["username"]} | 🎭 Роль: {self.get_role_name()}')
        user_info.setStyleSheet('font-size: 13px; font-weight: bold; color: #2C3E50; padding: 10px; background-color: #ECF0F1; border-radius: 5px;')
        layout.addWidget(user_info)
        
        # Создаем вкладки
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet(get_tab_widget_style())
        self.create_tabs()
        layout.addWidget(self.tab_widget)
        
        central_widget.setLayout(layout)
    
    def create_menu(self):
        """Создает меню приложения"""
        menubar = self.menuBar()
        
        # Меню Файл
        file_menu = menubar.addMenu('Файл')
        
        exit_action = file_menu.addAction('Выход')
        exit_action.triggered.connect(self.close)
        
        # Меню Отчеты (только для диспетчера и админа)
        if self.auth_manager.is_dispatcher():
            reports_menu = menubar.addMenu('Отчеты')
            
            mileage_report_action = reports_menu.addAction('Отчет по пробегу')
            mileage_report_action.triggered.connect(self.show_mileage_report)
            
            fines_report_action = reports_menu.addAction('Отчет по штрафам')
            fines_report_action.triggered.connect(self.show_fines_report)
            
            status_report_action = reports_menu.addAction('Отчет по статусу ТС')
            status_report_action.triggered.connect(self.show_status_report)
        
        # Меню Справка
        help_menu = menubar.addMenu('Справка')
        
        about_action = help_menu.addAction('О программе')
        about_action.triggered.connect(self.show_about)
    
    def create_tabs(self):
        """Создает вкладки приложения"""
        # Вкладка водителей
        from src.views.drivers_tab import DriversTab
        self.drivers_tab = DriversTab(self.auth_manager)
        self.tab_widget.addTab(self.drivers_tab, 'Водители')
        
        # Вкладка транспортных средств
        from src.views.vehicles_tab import VehiclesTab
        self.vehicles_tab = VehiclesTab(self.auth_manager)
        self.tab_widget.addTab(self.vehicles_tab, 'Транспортные средства')
        
        # Вкладка назначений (только для диспетчера)
        if self.auth_manager.is_dispatcher():
            from src.views.assignments_tab import AssignmentsTab
            self.assignments_tab = AssignmentsTab(self.auth_manager)
            self.tab_widget.addTab(self.assignments_tab, 'Назначения')
            
            # Вкладка техосмотров
            from src.views.inspections_tab import InspectionsTab
            self.inspections_tab = InspectionsTab(self.auth_manager)
            self.tab_widget.addTab(self.inspections_tab, 'Техосмотры')
            
            # Вкладка страховок
            from src.views.insurance_tab import InsuranceTab
            self.insurance_tab = InsuranceTab(self.auth_manager)
            self.tab_widget.addTab(self.insurance_tab, 'Страховки')
            
            # Вкладка штрафов
            from src.views.fines_tab import FinesTab
            self.fines_tab = FinesTab(self.auth_manager)
            self.tab_widget.addTab(self.fines_tab, 'Штрафы')
            
            # Вкладка напоминаний
            from src.views.reminders_tab import RemindersTab
            self.reminders_tab = RemindersTab(self.auth_manager)
            self.tab_widget.addTab(self.reminders_tab, 'Напоминания')
    
    def get_role_name(self):
        """Возвращает название роли на русском"""
        roles = {
            'admin': 'Администратор',
            'dispatcher': 'Диспетчер',
            'driver': 'Водитель'
        }
        return roles.get(self.user['role'], self.user['role'])
    
    def show_mileage_report(self):
        """Показывает отчет по пробегу"""
        from src.views.reports.mileage_report_dialog import MileageReportDialog
        dialog = MileageReportDialog(self)
        dialog.exec_()
    
    def show_fines_report(self):
        """Показывает отчет по штрафам"""
        from src.views.reports.fines_report_dialog import FinesReportDialog
        dialog = FinesReportDialog(self)
        dialog.exec_()
    
    def show_status_report(self):
        """Показывает отчет по статусу ТС"""
        from src.views.reports.status_report_dialog import StatusReportDialog
        dialog = StatusReportDialog(self)
        dialog.exec_()
    
    def show_about(self):
        """Показывает информацию о программе"""
        QMessageBox.about(self, 'О программе', 
                         'Система учета водителей и транспортных средств\n'
                         'Версия 1.0.0\n\n'
                         'Дипломный проект\n'
                         'Модуль 1: Система учета водителей и транспортных средств')
