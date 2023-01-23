import pytest
from src.api.query import get_products, get_categories, get_user_average_spend
from unittest.mock import patch

from data import DUMMY_DB


@pytest.fixture(scope='session', autouse=True)
def mock_db():
    with patch.dict('src.api.query.db', DUMMY_DB) as mock_db:
        yield mock_db


def test_get_categories_returns_categories(mock_db):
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
    result = sorted(get_categories(), key=lambda x: x['id'])
    assert result == expected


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


def test_get_user_average_correctly_calculates_average_one_puchase(mock_db):
    expected = {"user": 10, "average_spend": 101.00}
    assert get_user_average_spend(10) == expected


def test_get_user_average_correctly_calculates_average(mock_db):
    expected = {"user": 8, "average_spend": 685.67}
    assert get_user_average_spend(8) == expected
