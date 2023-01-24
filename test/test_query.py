import pytest
from src.api.query import get_products, get_categories, \
    get_user_average_spend, process_query
from unittest.mock import patch
from src.data.sql import query_strings

test_categories_result = [
    {
        "id": 1,
        "name": "Baby"
    },
    {
        "id": 2,
        "name": "Movies"
    }
]

test_category_headers = ['id', 'name']

test_categories_data = [[1, "Baby"], [2, "Movies"]]

test_products_results = [
    {
        "id": 5,
        "title": "Car",
        "description": "Nice",
        "cost": 101.00,
        "categoryId": 2
    },
    {
        "id": 7,
        "title": "Sausages",
        "description": "Tasty",
        "cost": 978.00,
        "categoryId": 1
    }
]

test_products_expected = [
    {
        "id": 5,
        "title": "Car",
        "description": "Nice",
        "cost": 101.00,
        "category": "Movies"
    },
    {
        "id": 7,
        "title": "Sausages",
        "description": "Tasty",
        "cost": 978.00,
        "category": "Baby"
    }
]

test_products_data = [[5, "Car", "Nice", 101.00, 2],
                      [7, "Sausages", "Tasty", 978.00, 1]]

test_products_headers = [{'name': 'id'}, {'name': 'title'},
                         {'name': 'description'}, {'name': 'cost'},
                         {'name': 'categoryId'}]

sample_data = [['a', 'b', 'c'], ['d', 'e', 'f']]
sample_headers = [{'name': 'col1'}, {'name': 'col2'}, {'name': 'col3'}]
sample_result = [
    {
        "col1": 'a',
        "col2": 'b',
        "col3": 'c'
    },
    {
        "col1": 'd',
        "col2": 'e',
        "col3": 'f'
    }
]


def db_data(query):
    if query == 'test query':
        return sample_data
    elif query == query_strings['categories']:
        return test_categories_result
    elif query == query_strings['products']:
        return test_products_results
    return []


def test_process_query_returns_correct_dict_array():
    with patch('src.api.query.get_db_connection') as mock_conn:
        mock_conn().run.side_effect = db_data
        mock_conn().columns = sample_headers
        result = process_query('test query')
        assert result == sample_result


def test_get_categories_returns_categories():
    with patch('src.api.query.process_query',
               side_effect=db_data):
        result = get_categories()
        assert result == test_categories_result


def test_get_products_returns_products():
    with patch('src.api.query.process_query',
               side_effect=db_data):
        result = get_products()
        result_sorted = sorted(result, key=lambda r: r['id'])
        assert result_sorted == test_products_expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average_one_purchase():
    expected = {"user": 10, "average_spend": 101.00}
    assert get_user_average_spend(10) == expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average(mock_db):
    expected = {"user": 8, "average_spend": 685.67}
    assert get_user_average_spend(8) == expected
