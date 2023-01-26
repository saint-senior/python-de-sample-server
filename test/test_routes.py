import pytest
from src.api.routes import get_products, get_categories, \
    get_user_average_spend, process_query, get_db_connection, \
    DBConnectionException
from unittest.mock import patch
from src.data.sql import query_strings
from data import sample_data, categories_result, products_results, \
    sample_headers, sample_result, products_expected, single_sale, \
    multiple_sales


def db_data(query):
    if query == 'test query':
        return sample_data
    elif query == query_strings['categories']:
        return categories_result
    elif query == query_strings['products']:
        return products_results
    return []


def db_data_params(query, **params):
    if query == 'test params':
        return sample_data
    return []


@pytest.fixture
def mock_env():
    env_vars = {
        'DB_HOST': 'abc',
        'DB_PORT': '5432',
        'DB_USER': 'def',
        'DB_PASSWORD': 'password',
        'DB_DB': 'db'
    }
    with patch.dict('os.environ', env_vars) as mock_env:
        yield mock_env


@patch('src.api.routes.Connection', autospec=True)
def test_get_db_creates_connection(mock_conn, mock_env):
    get_db_connection()
    print(mock_conn.call_args)
    mock_conn.assert_called_with(
        host='abc',
        user='def',
        port='5432',
        password='password',
        database='db'
    )


def test_get_db_raises_error_on_incorrect_connection(mock_env):
    with pytest.raises(DBConnectionException):
        get_db_connection()


def test_process_query_returns_correct_dict_array():
    with patch('src.api.routes.get_db_connection') as mock_conn:
        mock_conn().run.side_effect = db_data
        mock_conn().columns = sample_headers
        result = process_query('test query')
        assert result == sample_result


def test_process_query_works_with_parameters(mock_env):
    with patch('src.api.routes.Connection', autospec=True) as mock_conn:
        mock_conn().columns = sample_headers
        mock_conn().run.side_effect = db_data_params
        result = process_query('test params', param1='x')
        assert result == sample_result
        mock_conn().run.assert_called_once_with('test params', param1='x')


def test_get_categories_returns_categories():
    with patch('src.api.routes.process_query',
               side_effect=db_data):
        result = get_categories()
        assert result == categories_result


def test_get_products_returns_products():
    with patch('src.api.routes.process_query',
               side_effect=db_data):
        result = get_products()
        result_sorted = sorted(result, key=lambda r: r['id'])
        assert result_sorted == products_expected


def test_get_user_average_correctly_calculates_average_one_purchase():
    with patch('src.api.routes.process_query',
               return_value=single_sale) as mock_process:
        expected = {"user": 10, "average_spend": 101.00}
        expected_query = query_strings['sales_average']
        result = get_user_average_spend(10)
        mock_process.assert_called_once_with(expected_query, user_id=10)
        assert result == expected


def test_get_user_average_correctly_calculates_average():
    with patch('src.api.routes.process_query',
               return_value=multiple_sales):
        expected = {"user": 10, "average_spend": 95.67}
        assert get_user_average_spend(10) == expected
