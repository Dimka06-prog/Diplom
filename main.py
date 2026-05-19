"""
Главный файл приложения для запуска системы учета водителей и транспортных средств
"""

import sys
from PyQt5.QtWidgets import QApplication
from src.views.login_window import LoginWindow


def main():
    app = QApplication(sys.argv)
    
    # Установка кодировки
    app.setStyle('Fusion')
    
    # Создание и отображение окна авторизации
    login_window = LoginWindow()
    login_window.show()
    
    # Запуск главного цикла приложения
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
