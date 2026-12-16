# Warehouse Report

[English](#english) | [Русский](#русский)

<a name="english"></a>
# 🇬🇧 English

A Python-based ETL project for processing warehouse inventory data, calculating stock metrics, and generating structured reports.

The project demonstrates CSV data extraction, data transformation, SQLite database operations, SQL aggregation, and JSON export.

## Features

### Data Extraction

- Reads product records from a CSV file.
- Processes product names, prices, and stock quantities.
- Uses Python's built-in `csv` module.

### Data Transformation

- Filters products with available stock (`quantity > 0`).
- Calculates the total value of each product's stock:

```python
total = price * quantity
```

- Calculates inventory metrics:
  - Number of products in stock.
  - Total inventory value.
  - Average product price.

### JSON Reporting

Generates two JSON reports:

- `norm_result.json` — detailed product records with calculated stock values.
- `product.json` — aggregated inventory metrics.

### SQLite Integration

The project also includes a separate database workflow that:

- Creates a SQLite database.
- Creates a `products` table.
- Loads product records from CSV using batch insertion.
- Executes SQL aggregate queries.
- Retrieves inventory information.
- Exports query results to JSON.

## Tech Stack

- **Python**
- **SQLite** — relational database.
- **SQL** — data aggregation and querying.
- **CSV / JSON** — input and output formats.
- **sqlite3** — database connectivity.

## ETL Workflow

### CSV to JSON

```text
products.csv
     |
     v
Extract CSV Data
     |
     v
Filter Available Stock
     |
     v
Calculate Stock Values
     |
     v
Generate Inventory Metrics
     |
     v
Export JSON Reports
```

### CSV to SQLite

```text
products.csv
     |
     v
Read and Transform Records
     |
     v
Load into SQLite
     |
     v
Execute SQL Queries
     |
     v
Calculate Inventory Metrics
     |
     v
Export Query Results
```

## SQL Operations

The SQLite workflow demonstrates:

- `CREATE TABLE IF NOT EXISTS`
- `DELETE FROM`
- `INSERT` with `executemany()`
- `COUNT()`
- `SUM()`
- `AVG()`
- `WHERE`
- Calculated SQL columns.

Example aggregation:

```sql
SELECT
    COUNT(*),
    SUM(price * quantity),
    AVG(price)
FROM products
WHERE quantity > 0;
```

## Project Structure

```text
warehouse-report/
├── data/
│   └── products.csv
├── output/
│   ├── norm_result.json
│   └── product.json
├── main.py
├── sql_data.py
├── warehouse.db
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/garginEG/Warehouser-report.git
cd Warehouser-report
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Prepare the input data

Make sure the following file exists:

```text
data/products.csv
```

The input data should contain product names, prices, and quantities.

### 4. Run the CSV-to-JSON pipeline

```bash
python main.py
```

The generated reports will be saved in the `output/` directory.

### 5. Run the SQLite workflow

```bash
python sql_data.py
```

This creates or updates `warehouse.db`, loads the CSV data, executes SQL queries, and exports detailed results.

## Important Notes

- The CSV-to-JSON and SQLite workflows are implemented as separate scripts.
- The SQLite workflow clears the existing records in the `products` table before loading the current CSV data.
- Both scripts may write to `output/norm_result.json`, so running one after another can overwrite the report.

## Learning Objectives

This project was created to practice:

- Working with structured CSV data.
- Building basic ETL workflows.
- Filtering and transforming records.
- Calculating business metrics.
- Working with SQLite databases.
- Executing SQL aggregate queries.
- Performing batch database inserts.
- Exporting structured JSON reports.

## Roadmap

- [ ] Separate extraction, transformation, and loading into reusable functions.
- [ ] Add data validation and error handling.
- [ ] Add automated tests.
- [ ] Improve database transaction handling.
- [ ] Add PostgreSQL support.
- [ ] Introduce structured logging.
- [ ] Add Docker support.

---

<a name="русский"></a>
# 🇷🇺 Русский

ETL-проект на Python для обработки складских данных, расчёта показателей товарных остатков и формирования структурированных отчётов.

Проект демонстрирует извлечение данных из CSV, трансформацию записей, работу с SQLite, SQL-агрегации и экспорт результатов в JSON.

## Возможности

### Извлечение данных

- Чтение товарных записей из CSV-файла.
- Обработка названий товаров, цен и количества на складе.
- Использование встроенного модуля Python `csv`.

### Трансформация данных

- Фильтрация товаров, доступных на складе (`quantity > 0`).
- Расчёт общей стоимости остатков каждого товара:

```python
total = price * quantity
```

- Расчёт складских показателей:
  - Количество товаров в наличии.
  - Общая стоимость складских остатков.
  - Средняя цена товара.

### Формирование JSON-отчётов

Генерируются два JSON-отчёта:

- `norm_result.json` — подробные записи о товарах с рассчитанной стоимостью остатков.
- `product.json` — агрегированные складские показатели.

### Интеграция с SQLite

В проекте также реализован отдельный сценарий работы с базой данных:

- Создание базы данных SQLite.
- Создание таблицы `products`.
- Загрузка товаров из CSV с помощью пакетной вставки.
- Выполнение SQL-агрегаций.
- Получение информации о складских остатках.
- Экспорт результатов SQL-запросов в JSON.

## Технологии

- **Python**
- **SQLite** — реляционная база данных.
- **SQL** — агрегация и обработка данных.
- **CSV / JSON** — форматы входных и выходных данных.
- **sqlite3** — подключение к базе данных.

## ETL-процесс

### CSV в JSON

```text
products.csv
     |
     v
Извлечение CSV-данных
     |
     v
Фильтрация товаров в наличии
     |
     v
Расчёт стоимости остатков
     |
     v
Расчёт складских показателей
     |
     v
Экспорт JSON-отчётов
```

### CSV в SQLite

```text
products.csv
     |
     v
Чтение и трансформация записей
     |
     v
Загрузка в SQLite
     |
     v
Выполнение SQL-запросов
     |
     v
Расчёт складских показателей
     |
     v
Экспорт результатов
```

## Используемые SQL-операции

Сценарий работы с SQLite демонстрирует:

- `CREATE TABLE IF NOT EXISTS`
- `DELETE FROM`
- `INSERT` с использованием `executemany()`
- `COUNT()`
- `SUM()`
- `AVG()`
- `WHERE`
- Вычисляемые столбцы в SQL-запросах.

Пример агрегирующего запроса:

```sql
SELECT
    COUNT(*),
    SUM(price * quantity),
    AVG(price)
FROM products
WHERE quantity > 0;
```

## Структура проекта

```text
warehouse-report/
├── data/
│   └── products.csv
├── output/
│   ├── norm_result.json
│   └── product.json
├── main.py
├── sql_data.py
├── warehouse.db
└── README.md
```

## Запуск проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/garginEG/Warehouser-report.git
cd Warehouser-report
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Подготовка входных данных

Убедись, что существует файл:

```text
data/products.csv
```

Входной CSV должен содержать названия товаров, цены и количество на складе.

### 4. Запуск CSV-to-JSON пайплайна

```bash
python main.py
```

Сформированные отчёты будут сохранены в папке `output/`.

### 5. Запуск SQLite-сценария

```bash
python sql_data.py
```

Скрипт создаёт или обновляет `warehouse.db`, загружает CSV-данные, выполняет SQL-запросы и экспортирует результаты.

## Важные замечания

- Обработка CSV-to-JSON и сценарий SQLite реализованы в отдельных скриптах.
- SQLite-сценарий очищает существующие записи таблицы `products` перед загрузкой актуальных CSV-данных.
- Оба скрипта могут записывать результат в `output/norm_result.json`, поэтому последовательный запуск одного и другого может перезаписать отчёт.

## Что демонстрирует проект

Проект создан для практики следующих навыков:

- Работа со структурированными CSV-данными.
- Создание базовых ETL-процессов.
- Фильтрация и трансформация записей.
- Расчёт бизнес-показателей.
- Работа с базами данных SQLite.
- Выполнение SQL-агрегаций.
- Пакетная вставка данных в БД.
- Экспорт структурированных JSON-отчётов.

## Планы развития

- [ ] Разделить извлечение, трансформацию и загрузку на переиспользуемые функции.
- [ ] Добавить валидацию данных и обработку ошибок.
- [ ] Добавить автоматические тесты.
- [ ] Улучшить управление транзакциями.
- [ ] Добавить поддержку PostgreSQL.
- [ ] Внедрить структурированное логирование.
- [ ] Добавить поддержку Docker.