"""
Модель данных для транспортного средства
"""

from datetime import date
from typing import Optional, Dict, Any


class Vehicle:
    """Класс representing транспортное средство"""
    
    def __init__(self, id: Optional[int] = None, brand: str = '', 
                 model: str = '', vin: str = '', license_plate: str = '',
                 year: int = 0, mileage: int = 0, status: str = 'available',
                 purchase_date: date = None):
        self.id = id
        self.brand = brand
        self.model = model
        self.vin = vin
        self.license_plate = license_plate
        self.year = year
        self.mileage = mileage
        self.status = status
        self.purchase_date = purchase_date
    
    def to_dict(self) -> Dict[str, Any]:
        """Преобразует объект ТС в словарь"""
        return {
            'id': self.id,
            'brand': self.brand,
            'model': self.model,
            'vin': self.vin,
            'license_plate': self.license_plate,
            'year': self.year,
            'mileage': self.mileage,
            'status': self.status,
            'purchase_date': self.purchase_date
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Vehicle':
        """Создает объект ТС из словаря"""
        return cls(
            id=data.get('id'),
            brand=data.get('brand', ''),
            model=data.get('model', ''),
            vin=data.get('vin', ''),
            license_plate=data.get('license_plate', ''),
            year=data.get('year', 0),
            mileage=data.get('mileage', 0),
            status=data.get('status', 'available'),
            purchase_date=data.get('purchase_date')
        )
    
    def __repr__(self):
        return f"Vehicle(id={self.id}, brand='{self.brand}', model='{self.model}', license_plate='{self.license_plate}')"
