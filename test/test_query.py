import pytest
from src.api.query import get_products, get_categories, get_user_average_spend
from unittest.mock import patch, DEFAULT
from src.data.sql import query_strings

test_categories = [
    {
        "id": 1,
        "name": "Baby"
    },
    {
        "id": 2,
        "name": "Movies"
    }
]


def db_data(query):
    if query == query_strings['categories']:
        return [[1, "Baby"], [2, "Movies"]]
    elif query == query_strings['products']:
        return [[5, "Luxurious Fresh Car",
                    ("The beautiful range of Apple Naturalé "
                        "that has an exciting mix of natural ingredients. "
                        "With the Goodness of 100% Natural Ingredients"),
                101.00, 2],
                [7, "Refined Steel Sausages",
                 ("Boston's most advanced compression wear "
                  "technology increases muscle oxygenation, "
                  "stabilizes active muscles"),
                978.00, 1]
                ]
    return []


def test_get_categories_returns_categories():
    with patch('src.api.query.get_db_connection') as mock_conn:
        mock_conn().run.side_effect = db_data
        mock_conn().columns = [{'name': 'id'}, {'name': 'name'}]
        result = get_categories()
        result_sorted = sorted(result, key=lambda x: x['id'])
        assert result_sorted == test_categories


def test_get_products_returns_correct_products():
    with patch.multiple('src.api.query',
                        get_db_connection=DEFAULT,
                        get_categories=DEFAULT) as mocks:
        mock_conn = mocks['get_db_connection']
        mock_categories = mocks['get_categories']
        mock_conn().run.side_effect = db_data
        mock_conn().columns = [{'name': 'id'}, {'name': 'title'},
                               {'name': 'description'}, {'name': 'cost'},
                               {'name': 'categoryId'}]
        mock_categories.return_value = test_categories
        expected = [
            {
                "id": 5,
                "title": "Luxurious Fresh Car",
                "description":
                    ("The beautiful range of Apple Naturalé "
                        "that has an exciting mix of natural ingredients. "
                        "With the Goodness of 100% Natural Ingredients"),
                "cost": 101.00,
                "category": 'Movies'
            },
            {
                "id": 7,
                "title": "Refined Steel Sausages",
                "description": ("Boston's most advanced compression wear "
                                "technology increases muscle oxygenation, "
                                "stabilizes active muscles"),
                "cost": 978.00,
                "category": 'Baby'
            }
        ]
        result = sorted(get_products(), key=lambda x: x['id'])
        assert result == expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average_one_purchase(mock_db):
    expected = {"user": 10, "average_spend": 101.00}
    assert get_user_average_spend(10) == expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average(mock_db):
    expected = {"user": 8, "average_spend": 685.67}
    assert get_user_average_spend(8) == expected
