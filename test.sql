INSERT INTO positions (group_id, name)
SELECT id, 'Тестовый программист'
FROM position_groups g WHERE g.name = 'IT отдел'
  AND NOT EXISTS (SELECT 1 FROM positions p WHERE p.group_id = g.id AND p.name = 'Тестовый программист');

INSERT INTO positions (group_id, name)
SELECT id, 'Тестовый системный администратор'
FROM position_groups g WHERE g.name = 'IT отдел'
  AND NOT EXISTS (SELECT 1 FROM positions p WHERE p.group_id = g.id AND p.name = 'Тестовый системный администратор');

INSERT INTO positions (group_id, name)
SELECT id, 'Тестовый бухгалтер'
FROM position_groups g WHERE g.name = 'Бухгалтерия'
  AND NOT EXISTS (SELECT 1 FROM positions p WHERE p.group_id = g.id AND p.name = 'Тестовый бухгалтер');

INSERT INTO employees (last_name, first_name, middle_name, birth_date, position_id, inn)
SELECT 'Иванов', 'Иван', 'Иванович', DATE '1995-05-14', p.id, '0000000001'
FROM positions p WHERE p.name = 'Тестовый программист'
  AND NOT EXISTS (
      SELECT 1 FROM employees e
      WHERE e.position_id = p.id AND e.last_name = 'Иванов' AND e.first_name = 'Иван'
  );

INSERT INTO employees (last_name, first_name, middle_name, birth_date, position_id, inn)
SELECT 'Петрова', 'Анна', 'Сергеевна', DATE '1998-09-21', p.id, '0000000002'
FROM positions p WHERE p.name = 'Тестовый системный администратор'
  AND NOT EXISTS (
      SELECT 1 FROM employees e
      WHERE e.position_id = p.id AND e.last_name = 'Петрова' AND e.first_name = 'Анна'
  );

INSERT INTO employees (last_name, first_name, middle_name, birth_date, position_id, inn)
SELECT 'Сидоров', 'Павел', NULL, DATE '1990-02-10', p.id, '0000000003'
FROM positions p WHERE p.name = 'Тестовый бухгалтер'
  AND NOT EXISTS (
      SELECT 1 FROM employees e
      WHERE e.position_id = p.id AND e.last_name = 'Сидоров' AND e.first_name = 'Павел'
  );

-- Основные данные для проверки карточки Иванова.
UPDATE employees e
SET inn = '0000000001', date_start = DATE '2022-09-01',
    work_phone = '+7 000 000-00-01', home_phone = '+7 000 000-00-02',
    self_phone = '+7 000 000-00-03', note = 'Тестовая карточка работника'
WHERE e.last_name = 'Иванов' AND e.first_name = 'Иван'
  AND e.birth_date = DATE '1995-05-14'
  AND EXISTS (
      SELECT 1 FROM positions p
      WHERE p.id = e.position_id AND p.name = 'Тестовый программист'
  );

UPDATE employees e
SET status = 'dismissed'
WHERE e.last_name = 'Сидоров' AND e.first_name = 'Павел'
  AND e.birth_date = DATE '1990-02-10'
  AND EXISTS (
      SELECT 1 FROM positions p
      WHERE p.id = e.position_id AND p.name = 'Тестовый бухгалтер'
  );

-- Связанные записи для вкладок карточки Иванова.
INSERT INTO employee_passports
    (employee_id, series, number, issued_by, issue_date, department_code,
     registration_adress, verified, verified_at, verified_by)
SELECT e.id, '0000', '000001', 'Учебный отдел', DATE '2015-06-15', '000-000',
       'Учебный город, ул. Тестовая, д. 1', 1, TIMESTAMP '2024-01-15 10:00:00', e.id
FROM employees e WHERE e.inn = '0000000001'
  AND NOT EXISTS (SELECT 1 FROM employee_passports ep WHERE ep.employee_id = e.id);

INSERT INTO education (employee_id, institution, speciality, year_end)
SELECT e.id, 'Учебный технический университет', 'Прикладная информатика', 2017
FROM employees e WHERE e.inn = '0000000001'
  AND NOT EXISTS (
      SELECT 1 FROM education ed
      WHERE ed.employee_id = e.id AND ed.institution = 'Учебный технический университет'
  );

INSERT INTO employee_languages (employee_id, language_id)
SELECT e.id, l.id
FROM employees e CROSS JOIN languages l
WHERE e.inn = '0000000001' AND l.name IN ('Русский', 'Английский')
  AND NOT EXISTS (
      SELECT 1 FROM employee_languages el
      WHERE el.employee_id = e.id AND el.language_id = l.id
  );

INSERT INTO military (employee_id, is_registered, category, rank, vus, office)
SELECT e.id, 1, '1', 'Рядовой', '000000', 'Учебный военкомат'
FROM employees e WHERE e.inn = '0000000001'
  AND NOT EXISTS (SELECT 1 FROM military m WHERE m.employee_id = e.id);

COMMIT;
