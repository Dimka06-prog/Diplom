"""
Стили для оформления GUI интерфейса
"""

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPalette


# Цветовая схема
COLORS = {
    'primary': '#2C3E50',
    'secondary': '#3498DB',
    'accent': '#E74C3C',
    'success': '#27AE60',
    'warning': '#F39C12',
    'info': '#1ABC9C',
    'light': '#ECF0F1',
    'dark': '#34495E',
    'white': '#FFFFFF',
    'background': '#F5F6FA',
    'text': '#2C3E50',
    'border': '#BDC3C7'
}


def get_button_style(button_type='primary'):
    """Возвращает стиль для кнопки"""
    styles = {
        'primary': f"""
            QPushButton {{
                background-color: {COLORS['primary']};
                color: {COLORS['white']};
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-size: 13px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {COLORS['secondary']};
            }}
            QPushButton:pressed {{
                background-color: {COLORS['dark']};
            }}
        """,
        'secondary': f"""
            QPushButton {{
                background-color: {COLORS['secondary']};
                color: {COLORS['white']};
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: {COLORS['info']};
            }}
        """,
        'success': f"""
            QPushButton {{
                background-color: {COLORS['success']};
                color: {COLORS['white']};
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: #2ECC71;
            }}
        """,
        'danger': f"""
            QPushButton {{
                background-color: {COLORS['accent']};
                color: {COLORS['white']};
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: #C0392B;
            }}
        """,
        'warning': f"""
            QPushButton {{
                background-color: {COLORS['warning']};
                color: {COLORS['white']};
                border: none;
                border-radius: 5px;
                padding: 8px 16px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background-color: #E67E22;
            }}
        """
    }
    return styles.get(button_type, styles['primary'])


def get_table_style():
    """Возвращает стиль для таблицы"""
    return f"""
        QTableWidget {{
            background-color: {COLORS['white']};
            alternate-background-color: {COLORS['light']};
            border: 1px solid {COLORS['border']};
            border-radius: 5px;
            gridline-color: {COLORS['border']};
            selection-background-color: {COLORS['secondary']};
            selection-color: {COLORS['white']};
        }}
        QTableWidget::item {{
            padding: 5px;
            border: none;
        }}
        QTableWidget::item:selected {{
            background-color: {COLORS['secondary']};
            color: {COLORS['white']};
        }}
        QHeaderView::section {{
            background-color: {COLORS['primary']};
            color: {COLORS['white']};
            padding: 8px;
            border: none;
            border-right: 1px solid {COLORS['dark']};
            border-bottom: 1px solid {COLORS['dark']};
            font-weight: bold;
        }}
        QTableWidget QTableCornerButton::section {{
            background-color: {COLORS['primary']};
            border: none;
        }}
    """


def get_input_style():
    """Возвращает стиль для полей ввода"""
    return f"""
        QLineEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
            background-color: {COLORS['white']};
            border: 1px solid {COLORS['border']};
            border-radius: 5px;
            padding: 8px;
            font-size: 13px;
        }}
        QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {{
            border: 2px solid {COLORS['secondary']};
        }}
        QComboBox::drop-down {{
            border: none;
        }}
        QComboBox::down-arrow {{
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 5px solid {COLORS['text']};
        }}
    """


def get_group_box_style():
    """Возвращает стиль для групповых блоков"""
    return f"""
        QGroupBox {{
            border: 2px solid {COLORS['border']};
            border-radius: 5px;
            margin-top: 10px;
            padding-top: 10px;
            font-weight: bold;
            color: {COLORS['text']};
        }}
        QGroupBox::title {{
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 5px;
        }}
    """


def get_tab_widget_style():
    """Возвращает стиль для вкладок"""
    return f"""
        QTabWidget::pane {{
            border: 1px solid {COLORS['border']};
            background-color: {COLORS['white']};
            border-radius: 5px;
        }}
        QTabBar::tab {{
            background-color: {COLORS['light']};
            color: {COLORS['text']};
            padding: 10px 20px;
            border-top-left-radius: 5px;
            border-top-right-radius: 5px;
            margin-right: 2px;
        }}
        QTabBar::tab:selected {{
            background-color: {COLORS['secondary']};
            color: {COLORS['white']};
        }}
        QTabBar::tab:hover {{
            background-color: {COLORS['info']};
        }}
    """


def get_main_window_style():
    """Возвращает стиль для главного окна"""
    return f"""
        QMainWindow {{
            background-color: {COLORS['background']};
        }}
        QWidget {{
            background-color: {COLORS['background']};
            color: {COLORS['text']};
            font-size: 13px;
        }}
        QLabel {{
            color: {COLORS['text']};
            font-size: 13px;
        }}
    """


def apply_theme(app):
    """Применяет тему к приложению"""
    app.setStyle('Fusion')
    
    palette = QPalette()
    palette.setColor(QPalette.Window, QColor(COLORS['background']))
    palette.setColor(QPalette.WindowText, QColor(COLORS['text']))
    palette.setColor(QPalette.Base, QColor(COLORS['white']))
    palette.setColor(QPalette.AlternateBase, QColor(COLORS['light']))
    palette.setColor(QPalette.ToolTipBase, QColor(COLORS['white']))
    palette.setColor(QPalette.ToolTipText, QColor(COLORS['text']))
    palette.setColor(QPalette.Text, QColor(COLORS['text']))
    palette.setColor(QPalette.Button, QColor(COLORS['primary']))
    palette.setColor(QPalette.ButtonText, QColor(COLORS['white']))
    palette.setColor(QPalette.BrightText, QColor(COLORS['accent']))
    palette.setColor(QPalette.Link, QColor(COLORS['secondary']))
    palette.setColor(QPalette.Highlight, QColor(COLORS['secondary']))
    palette.setColor(QPalette.HighlightedText, QColor(COLORS['white']))
    
    app.setPalette(palette)
