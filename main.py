import csv
import json 

result = []

with open('data/products.csv' , 'r' , encoding='utf-8') as file:
    product = csv.DictReader(file)
    for stock_product in product:
        if int(stock_product['quantity']) > 0:
            stock_product['total'] = int(stock_product['price']) * int(stock_product['quantity'])
            result.append(stock_product)

def count_stock_product(result):
    count_result = len(result)
    total = 0
    average_price = 0
    price = 0
    for count_stock in result:
        if int(count_stock['quantity']) > 0:  
            total += int(count_stock['price']) * int(count_stock['quantity'])
            price += int(count_stock['price'])
    if count_result > 0:
        average_price = price / count_result
    return count_result , total , average_price

result_count_stock_product = count_stock_product(result)
print(result_count_stock_product)


if result:
    with open('output/product.json' , 'w' , encoding="utf-8") as file:
        json.dump(result_count_stock_product , file , ensure_ascii=False , indent=4)

    with open('output/norm_result.json' , 'w' , encoding="utf-8") as file:
            json.dump(result , file , ensure_ascii=False , indent=4)
else:
    print('Выполнить обработку невозможно, скорее всего <csv> пуст')