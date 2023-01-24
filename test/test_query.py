import pytest
from src.api.query import get_products, get_categories, \
    get_user_average_spend, process_query
from unittest.mock import patch
from src.data.sql import query_strings
from data import sample_data, categories_result, products_results, \
    sample_headers, sample_result, products_expected


def db_data(query):
    if query == 'test query':
        return sample_data
    elif query == query_strings['categories']:
        return categories_result
    elif query == query_strings['products']:
        return products_results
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
        assert result == categories_result


def test_get_products_returns_products():
    with patch('src.api.query.process_query',
               side_effect=db_data):
        result = get_products()
        result_sorted = sorted(result, key=lambda r: r['id'])
        assert result_sorted == products_expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average_one_purchase():
    expected = {"user": 10, "average_spend": 101.00}
    assert get_user_average_spend(10) == expected


@pytest.mark.skip
def test_get_user_average_correctly_calculates_average(mock_db):
    expected = {"user": 8, "average_spend": 685.67}
    assert get_user_average_spend(8) == expected
