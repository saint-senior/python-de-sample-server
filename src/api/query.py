from src.data.data_source import db
from pg8000.native import Connection, Error, DatabaseError
from src.data.sql import query_strings
import os


class DBConnectionException(Exception):

    def __init__(self, e):
        """Initialise with provided error message."""
        self.message = str(e)
        super().__init__(self.message)


def get_db_connection():
    try:
        DB_HOST = os.environ['DB_HOST']
        DB_PORT = os.environ['DB_PORT']
        DB_USER = os.environ['DB_USER']
        DB_PASSWORD = os.environ['DB_PASSWORD']
        DB_DB = os.environ['DB_DB']
        return Connection(
            host=DB_HOST,
            user=DB_USER,
            port=DB_PORT,
            password=DB_PASSWORD,
            database=DB_DB
        )
    except (Error, DatabaseError) as e:
        raise DBConnectionException(e)


def get_categories():
    query = query_strings['categories']
    try:
        conn = get_db_connection()
        result = conn.run(query)
        columns = [c['name'] for c in conn.columns]
    except DBConnectionException as e:
        raise RuntimeError(e)
    finally:
        conn.close()
    return [dict(zip(columns, r)) for r in result]


def get_products():
    query = query_strings['products']
    try:
        conn = get_db_connection()
        result = conn.run(query)
        columns = [c['name'] for c in conn.columns]
    except DBConnectionException as e:
        raise RuntimeError(e)
    finally:
        conn.close()
    products = [dict(zip(columns, r)) for r in result]
    return [construct_product(r) for r in products]


def construct_product(raw_product):
    categories = get_categories()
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
