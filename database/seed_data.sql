-- Тестовые данные для базы данных taxi_park
-- По 10 записей в каждую таблицу

USE taxi_park;

-- Удаление существующих данных (для чистой установки)
SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE reminders;
TRUNCATE TABLE mileage_records;
TRUNCATE TABLE fines;
TRUNCATE TABLE insurance_policies;
TRUNCATE TABLE technical_inspections;
TRUNCATE TABLE driver_vehicle_assignments;
TRUNCATE TABLE drivers;
TRUNCATE TABLE vehicles;
TRUNCATE TABLE users;
SET FOREIGN_KEY_CHECKS = 1;

-- Вставка администратора
INSERT INTO users (username, password_hash, role) VALUES
('admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'admin');

-- Вставка пользователей (диспетчеры и водители)
INSERT INTO users (username, password_hash, role) VALUES
('dispatcher1', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'dispatcher'),
('dispatcher2', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'dispatcher'),
('driver1', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver2', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver3', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver4', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver5', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver6', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver7', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver'),
('driver8', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5NU7bGZW7q8iS', 'driver');

-- Вставка водителей
INSERT INTO drivers (full_name, license_number, license_expiry, phone, address, hire_date, status, user_id) VALUES
('Иванов Иван Иванович', '77AB123456', '2025-06-15', '+79001234567', 'г. Москва, ул. Ленина, д.1', '2023-01-15', 'active', 3),
('Петров Петр Петрович', '77AB123457', '2025-07-20', '+79001234568', 'г. Москва, ул. Пушкина, д.2', '2023-02-10', 'active', 4),
('Сидоров Сидор Сидорович', '77AB123458', '2025-08-25', '+79001234569', 'г. Москва, ул. Гоголя, д.3', '2023-03-05', 'active', 5),
('Кузнецов Алексей Михайлович', '77AB123459', '2025-09-10', '+79001234570', 'г. Москва, ул. Толстого, д.4', '2023-04-20', 'active', 6),
('Морозов Дмитрий Сергеевич', '77AB123460', '2025-10-15', '+79001234571', 'г. Москва, ул. Чехова, д.5', '2023-05-12', 'active', 7),
('Волков Андрей Викторович', '77AB123461', '2025-11-20', '+79001234572', 'г. Москва, ул. Достоевского, д.6', '2023-06-08', 'active', 8),
('Соколов Николай Андреевич', '77AB123462', '2025-12-25', '+79001234573', 'г. Москва, ул. Тургенева, д.7', '2023-07-15', 'active', 9),
('Лебедев Максим Игоревич', '77AB123463', '2026-01-30', '+79001234574', 'г. Москва, ул. Некрасова, д.8', '2023-08-22', 'active', 10),
('Козлов Сергей Александрович', '77AB123464', '2026-02-28', '+79001234575', 'г. Москва, ул. Блока, д.9', '2023-09-10', 'inactive', NULL),
('Новиков Павел Дмитриевич', '77AB123465', '2026-03-15', '+79001234576', 'г. Москва, ул. Есенина, д.10', '2023-10-05', 'on_leave', NULL);

-- Вставка транспортных средств
INSERT INTO vehicles (brand, model, vin, license_plate, year, mileage, status, purchase_date) VALUES
('Toyota', 'Camry', 'JTDKN3DU5A0123456', 'А123БВ777', 2020, 45000, 'available', '2020-01-15'),
('Hyundai', 'Solaris', 'KMHCT51J2LU123456', 'В456ГЕ777', 2021, 38000, 'available', '2021-03-20'),
('Kia', 'Rio', 'KNAET5A27L1234567', 'Е789ЖЗ777', 2022, 25000, 'in_use', '2022-05-10'),
('Volkswagen', 'Polo', 'WVWZZZAUZPW123456', 'Ж012ИИ777', 2021, 52000, 'available', '2021-07-25'),
('Skoda', 'Rapid', 'TMBNJ6NE1L0123456', 'И345КК777', 2022, 31000, 'maintenance', '2022-09-15'),
('Renault', 'Logan', 'VF1LZE0F512345678', 'К678ЛМ777', 2020, 68000, 'available', '2020-11-30'),
('Lada', 'Vesta', 'XTA210950J1234567', 'М901НО777', 2023, 15000, 'in_use', '2023-02-18'),
('Nissan', 'Almera', 'SJNFAAN15U0123456', 'О234ПР777', 2021, 42000, 'available', '2021-04-22'),
('Chevrolet', 'Niva', 'X96821234567890123', 'Р567СТ777', 2020, 75000, 'maintenance', '2020-06-10'),
('UAZ', 'Patriot', 'Z96200012345678901', 'Т890УФ777', 2022, 28000, 'available', '2022-08-05');

-- Вставка назначений водителей на ТС
INSERT INTO driver_vehicle_assignments (driver_id, vehicle_id, assigned_date, returned_date, status) VALUES
(1, 3, '2024-01-10', NULL, 'active'),
(2, 7, '2024-01-15', NULL, 'active'),
(3, 1, '2024-01-05', '2024-01-20', 'completed'),
(4, 2, '2024-01-08', '2024-01-25', 'completed'),
(5, 4, '2024-01-12', NULL, 'active'),
(6, 8, '2024-01-18', NULL, 'active'),
(7, 6, '2024-01-20', '2024-02-01', 'completed'),
(8, 10, '2024-01-22', NULL, 'active'),
(1, 5, '2024-02-05', '2024-02-15', 'completed'),
(2, 9, '2024-02-10', NULL, 'active');

-- Вставка технических осмотров
INSERT INTO technical_inspections (vehicle_id, inspection_date, next_inspection_date, result, inspector_name, notes) VALUES
(1, '2024-01-15', '2025-01-15', 'passed', 'Иванов И.И.', 'Пройден успешно'),
(2, '2024-02-20', '2025-02-20', 'passed', 'Петров П.П.', 'Пройден успешно'),
(3, '2024-03-10', '2025-03-10', 'passed', 'Сидоров С.С.', 'Пройден успешно'),
(4, '2024-04-25', '2025-04-25', 'conditional', 'Кузнецов А.М.', 'Требуется замена тормозных колодок'),
(5, '2024-05-15', '2025-05-15', 'passed', 'Морозов Д.С.', 'Пройден успешно'),
(6, '2024-06-30', '2025-06-30', 'passed', 'Волков А.В.', 'Пройден успешно'),
(7, '2024-07-18', '2025-07-18', 'failed', 'Соколов Н.А.', 'Требуется ремонт подвески'),
(8, '2024-08-22', '2025-08-22', 'passed', 'Лебедев М.И.', 'Пройден успешно'),
(9, '2024-09-10', '2025-09-10', 'passed', 'Козлов С.А.', 'Пройден успешно'),
(10, '2024-10-05', '2025-10-05', 'passed', 'Новиков П.Д.', 'Пройден успешно');

-- Вставка страховых полисов
INSERT INTO insurance_policies (vehicle_id, policy_number, insurance_company, policy_type, start_date, end_date, premium_amount, status) VALUES
(1, 'POL-2024-001', 'Росгосстрах', 'osago', '2024-01-15', '2025-01-15', 8500.00, 'active'),
(2, 'POL-2024-002', 'Ингосстрах', 'kasko', '2024-02-20', '2025-02-20', 45000.00, 'active'),
(3, 'POL-2024-003', 'АльфаСтрахование', 'osago', '2024-03-10', '2025-03-10', 9200.00, 'active'),
(4, 'POL-2024-004', 'СОГАЗ', 'osago', '2024-04-25', '2025-04-25', 7800.00, 'active'),
(5, 'POL-2024-005', 'Ренессанс', 'kasko', '2024-05-15', '2025-05-15', 52000.00, 'active'),
(6, 'POL-2024-006', 'ВСК', 'osago', '2024-06-30', '2025-06-30', 8100.00, 'active'),
(7, 'POL-2024-007', 'Макс', 'osago', '2024-07-18', '2025-07-18', 8900.00, 'active'),
(8, 'POL-2024-008', 'Согласие', 'kasko', '2024-08-22', '2025-08-22', 48000.00, 'active'),
(9, 'POL-2024-009', 'Альянс', 'osago', '2024-09-10', '2025-09-10', 7500.00, 'active'),
(10, 'POL-2024-010', 'Национальная страховая компания', 'osago', '2024-10-05', '2025-10-05', 9500.00, 'active');

-- Вставка штрафов
INSERT INTO fines (driver_id, vehicle_id, fine_date, fine_number, amount, reason, status, payment_date, gibdd_reference) VALUES
(1, 3, '2024-01-20', '18812345670123', 3000.00, 'Превышение скорости', 'paid', '2024-02-15', 'REF-001'),
(2, 7, '2024-01-25', '18812345670124', 500.00, 'Неправильная парковка', 'unpaid', NULL, 'REF-002'),
(3, 1, '2024-02-05', '18812345670125', 1000.00, 'Проезд на запрещающий сигнал', 'paid', '2024-03-01', 'REF-003'),
(4, 2, '2024-02-10', '18812345670126', 2500.00, 'Превышение скорости', 'unpaid', NULL, 'REF-004'),
(5, 4, '2024-02-15', '18812345670127', 500.00, 'Не пристегнут ремень безопасности', 'paid', '2024-03-10', 'REF-005'),
(6, 8, '2024-02-20', '18812345670128', 1500.00, 'Нарушение правил обгона', 'unpaid', NULL, 'REF-006'),
(7, 6, '2024-02-25', '18812345670129', 3000.00, 'Превышение скорости', 'paid', '2024-03-20', 'REF-007'),
(8, 10, '2024-03-01', '18812345670130', 500.00, 'Разговор по телефону', 'unpaid', NULL, 'REF-008'),
(1, 5, '2024-03-05', '18812345670131', 2000.00, 'Неправильный поворот', 'paid', '2024-04-01', 'REF-009'),
(2, 9, '2024-03-10', '18812345670132', 1000.00, 'Не соблюдение полосы движения', 'unpaid', NULL, 'REF-010');

-- Вставка записей пробега
INSERT INTO mileage_records (vehicle_id, driver_id, record_date, start_mileage, end_mileage, distance, notes) VALUES
(1, 3, '2024-01-10', 44000, 44500, 500, 'Смена 1'),
(1, 3, '2024-01-11', 44500, 45100, 600, 'Смена 2'),
(2, 4, '2024-01-12', 37500, 38100, 600, 'Смена 1'),
(2, 4, '2024-01-13', 38100, 38700, 600, 'Смена 2'),
(3, 1, '2024-01-14', 24500, 25000, 500, 'Смена 1'),
(3, 1, '2024-01-15', 25000, 25600, 600, 'Смена 2'),
(4, 5, '2024-01-16', 51500, 52000, 500, 'Смена 1'),
(4, 5, '2024-01-17', 52000, 52600, 600, 'Смена 2'),
(5, 7, '2024-01-18', 30500, 31000, 500, 'Смена 1'),
(5, 7, '2024-01-19', 31000, 31600, 600, 'Смена 2');

-- Вставка напоминаний
INSERT INTO reminders (vehicle_id, driver_id, reminder_type, reminder_date, description, status) VALUES
(1, NULL, 'inspection', '2024-12-15', 'Техосмотр для Toyota Camry (А123БВ777)', 'pending'),
(2, NULL, 'insurance', '2025-01-20', 'Страховка для Hyundai Solaris (В456ГЕ777)', 'pending'),
(3, NULL, 'inspection', '2025-02-10', 'Техосмотр для Kia Rio (Е789ЖЗ777)', 'pending'),
(4, NULL, 'insurance', '2025-03-25', 'Страховка для Volkswagen Polo (Ж012ИИ777)', 'pending'),
(5, NULL, 'inspection', '2025-04-15', 'Техосмотр для Skoda Rapid (И345КК777)', 'pending'),
(6, NULL, 'insurance', '2025-05-30', 'Страховка для Renault Logan (К678ЛМ777)', 'pending'),
(7, NULL, 'inspection', '2025-06-18', 'Техосмотр для Lada Vesta (М901НО777)', 'pending'),
(8, NULL, 'insurance', '2025-07-22', 'Страховка для Nissan Almera (О234ПР777)', 'pending'),
(9, NULL, 'inspection', '2025-08-10', 'Техосмотр для Chevrolet Niva (Р567СТ777)', 'pending'),
(10, NULL, 'insurance', '2025-09-05', 'Страховка для UAZ Patriot (Т890УФ777)', 'pending');
