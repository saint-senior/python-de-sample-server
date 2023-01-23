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
