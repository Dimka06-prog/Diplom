-- Схема базы данных для системы учета водителей и транспортных средств
-- Таксопарк - Модуль 1

-- Создание базы данных
CREATE DATABASE IF NOT EXISTS taxi_park CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE taxi_park;

-- Таблица пользователей (для авторизации)
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('dispatcher', 'driver', 'admin') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- Таблица водителей
CREATE TABLE drivers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    license_number VARCHAR(20) UNIQUE NOT NULL,
    license_expiry DATE NOT NULL,
    phone VARCHAR(20),
    address TEXT,
    hire_date DATE NOT NULL,
    status ENUM('active', 'inactive', 'on_leave') DEFAULT 'active',
    user_id INT UNIQUE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
);

-- Таблица транспортных средств
CREATE TABLE vehicles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    vin VARCHAR(17) UNIQUE NOT NULL,
    license_plate VARCHAR(10) UNIQUE NOT NULL,
    year INT NOT NULL,
    mileage INT DEFAULT 0,
    status ENUM('available', 'in_use', 'maintenance', 'retired') DEFAULT 'available',
    purchase_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Таблица привязки водителей к транспортным средствам
CREATE TABLE driver_vehicle_assignments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT NOT NULL,
    vehicle_id INT NOT NULL,
    assigned_date DATE NOT NULL,
    returned_date DATE,
    status ENUM('active', 'completed') DEFAULT 'active',
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE
);

-- Таблица технических осмотров
CREATE TABLE technical_inspections (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT NOT NULL,
    inspection_date DATE NOT NULL,
    next_inspection_date DATE NOT NULL,
    result ENUM('passed', 'failed', 'conditional') NOT NULL,
    inspector_name VARCHAR(100),
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE
);

-- Таблица страховых полисов
CREATE TABLE insurance_policies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT NOT NULL,
    policy_number VARCHAR(50) UNIQUE NOT NULL,
    insurance_company VARCHAR(100) NOT NULL,
    policy_type ENUM('osago', 'kasko', 'other') NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    premium_amount DECIMAL(10, 2),
    status ENUM('active', 'expired', 'cancelled') DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE
);

-- Таблица штрафов
CREATE TABLE fines (
    id INT AUTO_INCREMENT PRIMARY KEY,
    driver_id INT,
    vehicle_id INT,
    fine_date DATE NOT NULL,
    fine_number VARCHAR(50) UNIQUE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    reason TEXT NOT NULL,
    status ENUM('unpaid', 'paid', 'appealed') DEFAULT 'unpaid',
    payment_date DATE,
    gibdd_reference VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE SET NULL,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE SET NULL
);

-- Таблица записей пробега
CREATE TABLE mileage_records (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT NOT NULL,
    driver_id INT NOT NULL,
    record_date DATE NOT NULL,
    start_mileage INT NOT NULL,
    end_mileage INT NOT NULL,
    distance INT NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE,
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE
);

-- Таблица напоминаний
CREATE TABLE reminders (
    id INT AUTO_INCREMENT PRIMARY KEY,
    vehicle_id INT,
    driver_id INT,
    reminder_type ENUM('inspection', 'insurance', 'license_expiry', 'other') NOT NULL,
    reminder_date DATE NOT NULL,
    description TEXT NOT NULL,
    status ENUM('pending', 'completed', 'dismissed') DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE,
    FOREIGN KEY (driver_id) REFERENCES drivers(id) ON DELETE CASCADE
);

-- Индексы для оптимизации запросов
CREATE INDEX idx_drivers_status ON drivers(status);
CREATE INDEX idx_vehicles_status ON vehicles(status);
CREATE INDEX idx_fines_status ON fines(status);
CREATE INDEX idx_insurance_end_date ON insurance_policies(end_date);
CREATE INDEX idx_inspections_next_date ON technical_inspections(next_inspection_date);
CREATE INDEX idx_reminders_status ON reminders(status);
CREATE INDEX idx_reminders_date ON reminders(reminder_date);

-- Вставка администратора по умолчанию (пароль: admin123)
INSERT INTO users (username, password_hash, role) VALUES 
('admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'admin');
