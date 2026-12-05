import sqlite3
import csv
import json

connection = sqlite3.connect('warehouse.db')
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY, 
    name TEXT,
    price INTEGER,
    quantity INTEGER
    )
""")

cursor.execute('DELETE FROM products')

product_data = []

with open('data/products.csv' , 'r' , encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for prod in reader:
        prods = (
            prod['name'],
            int(prod['price']),
            int(prod['quantity'])
        )

        product_data.append(prods)

cursor.executemany(
    "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
    product_data
)

cursor.execute("""
    SELECT 
        COUNT(*),
        SUM(price * quantity),
        AVG(price)
    FROM products
    WHERE quantity > 0
""")

result = cursor.fetchone()
remaining_positions = result[0]
total_stock_value = result[1]
average_price = result[2]
print(f'Количество позиций: {remaining_positions}')
print(f'Общая стоимость остатков: {total_stock_value}')
print(f'Средняя цена: {average_price}')


cursor.execute("""
    SELECT 
        price,
        name,
        quantity,
        price * quantity AS total_value
    FROM products
    WHERE quantity > 0
""")
result_check = cursor.fetchall()
for product in result_check:
     price = product[0]
     name = product[1]
     quantity = product[2]
     total = product[3]
     print(f'Цена: {price}, Название: {name}, Количество: {quantity}, Общая стоимость: {total}')

products = []
for row in result_check:

    price = row[0]
    name = row[1]
    quantity = row[2]
    total = row[3]

    product_dict = {'price':price , 
                    'name':name , 
                    'quantity':quantity , 
                    'total':total}
    
    products.append(product_dict)

print(products)

with open('output/norm_result.json', 'w', encoding='utf-8') as file:
    json.dump(products, file, ensure_ascii=False, indent=4)

connection.commit()
connection.close()

print('Данные из CSV успешно загружены в БД')