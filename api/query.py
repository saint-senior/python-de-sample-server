from data.data import db

CATEGORIES = db['categories']

def get_categories():
    return CATEGORIES