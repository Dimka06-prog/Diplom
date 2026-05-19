"""
Окно авторизации
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox, QGroupBox)
from PyQt5.QtCore import Qt
from src.utils.auth import AuthManager
from src.utils.styles import get_main_window_style, get_button_style, get_input_style, get_group_box_style


class LoginWindow(QWidget):
    """Окно входа в систему"""
    
    def __init__(self):
        super().__init__()
        self.auth_manager = AuthManager()
        self.main_window = None
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Вход в систему - Таксопарк')
        self.setFixedSize(450, 350)
        self.setStyleSheet(get_main_window_style())
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(15)
        
        # Заголовок
        title_label = QLabel('🚗 Система учета водителей и ТС')
        title_label.setStyleSheet('font-size: 20px; font-weight: bold; color: #2C3E50;')
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)
        
        subtitle_label = QLabel('Таксопарк - Модуль 1')
        subtitle_label.setStyleSheet('font-size: 12px; color: #7F8C8D;')
        subtitle_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle_label)
        
        layout.addSpacing(20)
        
        # Группа полей ввода
        group_box = QGroupBox('Авторизация')
        group_box.setStyleSheet(get_group_box_style())
        group_layout = QVBoxLayout()
        group_layout.setSpacing(10)
        
        # Поле username
        username_label = QLabel('👤 Логин:')
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Введите логин')
        self.username_input.setStyleSheet(get_input_style())
        group_layout.addWidget(username_label)
        group_layout.addWidget(self.username_input)
        
        # Поле password
        password_label = QLabel('🔒 Пароль:')
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setPlaceholderText('Введите пароль')
        self.password_input.setStyleSheet(get_input_style())
        group_layout.addWidget(password_label)
        group_layout.addWidget(self.password_input)
        
        group_box.setLayout(group_layout)
        layout.addWidget(group_box)
        
        layout.addSpacing(20)
        
        # Кнопка входа
        self.login_button = QPushButton('🔓 Войти в систему')
        self.login_button.clicked.connect(self.login)
        self.login_button.setStyleSheet(get_button_style('primary'))
        self.login_button.setMinimumHeight(45)
        layout.addWidget(self.login_button)
        
        # Информация о дефолтном пароле
        info_label = QLabel('Логин: admin | Пароль: admin123')
        info_label.setStyleSheet('font-size: 11px; color: #95A5A6;')
        info_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(info_label)
        
        self.setLayout(layout)
    
    def login(self):
        """Обработка входа в систему"""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        if not username or not password:
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля')
            return
        
        try:
            user = self.auth_manager.authenticate(username, password)
            if user:
                QMessageBox.information(self, 'Успех', f'Добро пожаловать, {username}!')
                self.open_main_window(user)
            else:
                QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль')
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка при входе: {str(e)}')
    
    def open_main_window(self, user):
        """Открывает главное окно приложения"""
        from src.views.main_window import MainWindow
        self.main_window = MainWindow(user, self.auth_manager)
        self.main_window.show()
        self.close()
