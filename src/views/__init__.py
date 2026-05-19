"""
Инициализация модуля представлений
"""

from .login_window import LoginWindow
from .main_window import MainWindow
from .drivers_tab import DriversTab
from .vehicles_tab import VehiclesTab
from .assignments_tab import AssignmentsTab
from .inspections_tab import InspectionsTab
from .insurance_tab import InsuranceTab
from .fines_tab import FinesTab
from .reminders_tab import RemindersTab

__all__ = [
    'LoginWindow', 
    'MainWindow', 
    'DriversTab', 
    'VehiclesTab', 
    'AssignmentsTab',
    'InspectionsTab',
    'InsuranceTab',
    'FinesTab',
    'RemindersTab'
]
