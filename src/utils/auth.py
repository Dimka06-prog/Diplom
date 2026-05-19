"""
Модуль для аутентификации и авторизации пользователей
"""

import bcrypt
from typing import Optional, Dict, Any
from src.utils.db_connection import get_db_connection


class AuthManager:
    """Менеджер аутентификации и авторизации"""
    
    def __init__(self):
        self.db = get_db_connection()
        self.current_user = None
    
    def hash_password(self, password: str) -> str:
        """Хеширует пароль"""
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Проверяет пароль"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))
    
    def create_user(self, username: str, password: str, role: str) -> int:
        """Создает нового пользователя"""
        query = """
        INSERT INTO users (username, password_hash, role)
        VALUES (%s, %s, %s)
        """
        try:
            cursor = self.db.get_cursor()
            hashed_password = self.hash_password(password)
            cursor.execute(query, (username, hashed_password, role))
            self.db.commit()
            user_id = cursor.lastrowid
            return user_id
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при создании пользователя: {e}")
    
    def authenticate(self, username: str, password: str) -> Optional[Dict[str, Any]]:
        """Аутентифицирует пользователя"""
        query = "SELECT * FROM users WHERE username = %s AND is_active = TRUE"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (username,))
            user = cursor.fetchone()
            
            if user and self.verify_password(password, user['password_hash']):
                self.current_user = user
                return user
            return None
        except Exception as e:
            raise Exception(f"Ошибка при аутентификации: {e}")
    
    def logout(self):
        """Выполняет выход пользователя"""
        self.current_user = None
    
    def is_authenticated(self) -> bool:
        """Проверяет, аутентифицирован ли пользователь"""
        return self.current_user is not None
    
    def get_current_user(self) -> Optional[Dict[str, Any]]:
        """Возвращает текущего пользователя"""
        return self.current_user
    
    def has_role(self, role: str) -> bool:
        """Проверяет, имеет ли текущий пользователя указанную роль"""
        if not self.current_user:
            return False
        return self.current_user['role'] == role
    
    def is_dispatcher(self) -> bool:
        """Проверяет, является ли пользователь диспетчером"""
        return self.has_role('dispatcher') or self.has_role('admin')
    
    def is_driver(self) -> bool:
        """Проверяет, является ли пользователь водителем"""
        return self.has_role('driver')
    
    def is_admin(self) -> bool:
        """Проверяет, является ли пользователь администратором"""
        return self.has_role('admin')
    
    def get_user_by_id(self, user_id: int) -> Optional[Dict[str, Any]]:
        """Получает пользователя по ID"""
        query = "SELECT * FROM users WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            cursor.execute(query, (user_id,))
            return cursor.fetchone()
        except Exception as e:
            raise Exception(f"Ошибка при получении пользователя: {e}")
    
    def change_password(self, user_id: int, old_password: str, new_password: str) -> bool:
        """Изменяет пароль пользователя"""
        user = self.get_user_by_id(user_id)
        if not user:
            return False
        
        if not self.verify_password(old_password, user['password_hash']):
            return False
        
        query = "UPDATE users SET password_hash = %s WHERE id = %s"
        try:
            cursor = self.db.get_cursor()
            hashed_password = self.hash_password(new_password)
            cursor.execute(query, (hashed_password, user_id))
            self.db.commit()
            return cursor.rowcount > 0
        except Exception as e:
            self.db.rollback()
            raise Exception(f"Ошибка при изменении пароля: {e}")
