import pytest
from src.api.query import get_products, get_categories, get_user_average_spend
from unittest.mock import patch
from src.data.sql import query_strings


def db_data(query):
    if query == query_strings['categories']:
        return [[1, "Baby"], [2, "Movies"]]
    return []


def test_get_categories_returns_categories():
    with patch('src.api.query.get_db_connection') as mock_conn:
        mock_conn().run.side_effect = db_data
        mock_conn().columns = [{'name': 'id'}, {'name':'name'}]
        expected = [
            {
                "id": 1,
                "name": "Baby"
            },
            {
                "id": 2,
                "name": "Movies"
            }
        ]
        result = get_categories()
        result_sorted = sorted(result, key=lambda x: x['id'])
        assert result_sorted == expected

    @pytest.mark.skip
    def test_get_products_returns_correct_products(mock_db):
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
def test_get_user_average_correctly_calculates_average_one_puchase(mock_db):
    expected = {"user": 10, "average_spend": 101.00}
    assert get_user_average_spend(10) == expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average(mock_db):
    expected = {"user": 8, "average_spend": 685.67}
    assert get_user_average_spend(8) == expected
