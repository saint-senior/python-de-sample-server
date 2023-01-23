from src.data.data_source import db


def get_categories():
    return db['categories']


def get_products():
    products = db['products']
    return [construct_product(r) for r in products]


def construct_product(raw_product):
    categories = db['categories']
    category_id = raw_product['categoryId']
    category_names = [d['name'] for d in categories if d['id'] == category_id]
    category_name = category_names[0]
    return {
        "category": category_name,
        "cost": raw_product['cost'],
        "description": raw_product['description'],
        "id": raw_product['id'],
        "title": raw_product['title']
    }


def get_user_average_spend(user_id):
    sales = [s for s in db['sales'] if s['buyerId'] == int(user_id)]
    spends = [p['cost']
              for s in sales for p in db['products']
              if s['productId'] == p['id']]
    total = 0
    count = 0
    for spend in spends:
        total += spend
        count += 1
    return {
        "user": user_id,
        "average_spend": round(total / count, 2)
    }


def get_product(product_id):
    return {
        "status": 200
    }


def get_users():
    return {
        "status": 200
    }


def get_user_sales(user_id, date_from, date_to):
    return {
        "status": 200
    }


def get_user_sales_latest(user_id):
    return {
        "status": 200
    }
