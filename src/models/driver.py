"""
Модель данных для водителя
"""

from datetime import date
from typing import Optional, Dict, Any


class Driver:
    """Класс representing водителя"""
    
    def __init__(self, id: Optional[int] = None, full_name: str = '', 
                 license_number: str = '', license_expiry: date = None,
                 phone: str = '', address: str = '', hire_date: date = None,
                 status: str = 'active', user_id: Optional[int] = None):
        self.id = id
        self.full_name = full_name
        self.license_number = license_number
        self.license_expiry = license_expiry
        self.phone = phone
        self.address = address
        self.hire_date = hire_date
        self.status = status
        self.user_id = user_id
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразует объект водителя в словарь"""
        return {
            'id': self.id,
            'full_name': self.full_name,
            'license_number': self.license_number,
            'license_expiry': self.license_expiry,
            'phone': self.phone,
            'address': self.address,
            'hire_date': self.hire_date,
            'status': self.status,
            'user_id': self.user_id
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Driver':
        """Создает объект водителя из словаря"""
        return cls(
            id=data.get('id'),
            full_name=data.get('full_name', ''),
            license_number=data.get('license_number', ''),
            license_expiry=data.get('license_expiry'),
            phone=data.get('phone', ''),
            address=data.get('address', ''),
            hire_date=data.get('hire_date'),
            status=data.get('status', 'active'),
            user_id=data.get('user_id')
        )
    
    def __repr__(self):
        return f"Driver(id={self.id}, full_name='{self.full_name}', license_number='{self.license_number}')"
