import pytest
from fastapi.testclient import TestClient
from src.api.app import app
from src.api.routes import (
    # get_products,
    get_categories,
    # get_user_average_spend,
    process_query,
    get_db_connection,
    DBConnectionException,
    # get_product,
    # get_users,
    # get_user_sales,
    # get_user_sales_latest,
)
from unittest.mock import patch
from src.data.sql import query_strings
from data import (
    sample_data,
    categories_result,
    multiple_sales,
    sample_headers,
    sample_result,
    products_expected,
    single_sale,
    products_results,
    users_results,
    user_sales_results,
)
from dotenv import load_dotenv


def db_data(query):
    if query == "test query":
        return sample_data
    elif query == query_strings["categories"]:
        return categories_result
    elif query == query_strings["products"]:
        return products_expected
    return []


def dummy_process(query, **kwargs):
    if query == query_strings["categories"]:
        return categories_result
    elif query == query_strings["products"]:
        return products_results
    elif query == query_strings["product"]:
        ((key, param),) = kwargs.items()
        result = [p for p in products_results if p["id"] == int(param)]
        assert len(result) == 1
        return result[0]
    elif query == query_strings["users"]:
        return users_results
    elif query == query_strings["user_sales"]:
        return user_sales_results


def db_data_params(query, **params):
    if query == "test params":
        return sample_data
    return []


@pytest.fixture(scope="function")
def client():
    return TestClient(app)


@pytest.fixture
def mock_env():
    env_vars = {
        "DB_HOST": "abc",
        "DB_PORT": "5432",
        "DB_USER": "def",
        "DB_PASSWORD": "password",
        "DB_DB": "db",
    }
    with patch.dict("os.environ", env_vars) as mock_env:
        yield mock_env


@pytest.mark.describe("Helpers")
@pytest.mark.it("Creates DB connection")
@patch("src.api.routes.Connection", autospec=True)
def test_get_db_connection(mock_conn, mock_env, client):
    get_db_connection()
    print(mock_conn.call_args)
    mock_conn.assert_called_with(
        host="abc", user="def", port="5432", password="password", database="db"
    )


@pytest.mark.describe("Helpers")
@pytest.mark.it("Raises DB connection error")
def test_db_error(mock_env, client):
    with pytest.raises(DBConnectionException):
        get_db_connection()


@pytest.mark.describe("Helpers")
@pytest.mark.it("Query processor returns correctly formatted dict")
def test_process_query(client):
    with patch("src.api.routes.get_db_connection") as mock_conn:
        mock_conn().run.side_effect = db_data
        mock_conn().columns = sample_headers
        result = process_query("test query")
        assert result == sample_result


@pytest.mark.describe("Helpers")
@pytest.mark.it("Query processor uses parameters")
def test_query_parameters(mock_env, client):
    with patch("src.api.routes.Connection", autospec=True) as mock_conn:
        mock_conn().columns = sample_headers
        mock_conn().run.side_effect = db_data_params
        result = process_query("test params", param1="x")
        assert result == sample_result
        mock_conn().run.assert_called_once_with("test params", param1="x")


@pytest.mark.describe("Routes")
@pytest.mark.it("/api/categories")
def test_categories(client):
    with patch("src.api.routes.process_query", side_effect=dummy_process):
        result = client.get("/api/categories")
        assert result.json() == categories_result


@pytest.mark.describe("Routes")
@pytest.mark.it("/api/products")
def test_get_products_returns_products(client):
    with patch("src.api.routes.process_query", side_effect=dummy_process):
        result = client.get("/api/products")
        assert result.json() == products_expected


@pytest.mark.describe("Routes")
@pytest.mark.it("/api/products/{product_id}")
def test_products_id(client):
    with patch("src.api.routes.process_query", side_effect=dummy_process):
        result = client.get("/api/products/7")
        assert result.json() == products_expected[1]


@pytest.mark.describe("Routes")
@pytest.mark.it("/users")
def test_users(client):
    with patch("src.api.routes.process_query", side_effect=dummy_process):
        result = client.get("/api/users")
        res_list = result.json()
        assert len(res_list) == 3
        assert res_list[0]["first_name"] == "Afton"
        assert res_list[1]["last_name"] == "Bergnaum"
        assert "email" not in res_list[1]


@pytest.mark.describe("Routes")
@pytest.mark.it("/users/{user_id}/average_spend - single purchase")
def test_get_user_average_calculates_average_one_purchase(client):
    patch_return = single_sale
    with patch(
        "src.api.routes.process_query", return_value=patch_return
    ) as mock_process:
        expected = {"user": 10, "average_spend": 101.00}
        expected_query = query_strings["sales_average"]
        result = client.get("/api/users/10/average_spend")
        mock_process.assert_called_once_with(expected_query, user_id=10)
        assert result.json() == expected


@pytest.mark.describe("Routes")
@pytest.mark.it("/users/{user_id}/average_spend - many purchases")
def test_get_user_average_correctly_calculates_average(client):
    patch_return = multiple_sales
    with patch("src.api.routes.process_query", return_value=patch_return):
        expected = {"user": 10, "average_spend": 95.67}
        result = client.get("/api/users/10/average_spend")
        assert result.json() == expected


@pytest.mark.describe("Routes")
@pytest.mark.it("/users/{user_id}/sales?...")
def test_user_sales(client):
    patch_results = [users_results, user_sales_results]
    with patch("src.api.routes.process_query", side_effect=patch_results):
        result = client.get('/api/users/3/sales?date_from=2022-10-01&date_to=2022-11-01')
        result_list = result.json()
        expected = {
            "user_id": 7,
            "sales_id": 373,
            "product_id": 9,
            "transaction_ts": "2022-10-06T11:34:50.096Z",
            "product_title": "Bespoke Wooden Bike",
            "cost": 393.000000000000000000000000000000,
            "category": "Garden",
        }
        assert len(result_list) == 2
        assert result_list[1] == expected
        assert result_list[0]["sales_id"] == 408


@pytest.mark.describe('Integration tests')
@pytest.mark.it('Correct response for user sales')
def test_user_sales_integration(client):
    result = client.get('/api/users/3/sales?date_from=2022-10-01&date_to=2022-10-11')
    result_list = result.json()
    assert len(result_list) == 5
    sale_ids = {s['sales_id'] for s in result_list}
    assert sale_ids == set([307, 519, 407, 421, 46])



# @pytest.mark.describe("Integration tests")
# @pytest.mark.it("Empty response for sales dates out of range")
# def test_sales_dates():
#     app = Flask("IntegrationTest")
#     with app.client():
#         load_dotenv()
#         result = get_user_sales(7, "2023-10-01", "2023-11-01")
#         result_list = result.json
#         assert len(result_list) == 0


# @pytest.mark.describe("Integration tests")
# @pytest.mark.it("Error response for nonexistent user")
# def test_nonexistent_user():
#     app = Flask("IntegrationTest")
#     with app.client():
#         load_dotenv()
#         result = get_user_sales(777, "2022-10-01", "2022-11-01")
#         result_val = result.json
#         assert result_val == {"user_id": 777, "query_error": "User does not exist"}


# @pytest.mark.describe("Integration tests")
# @pytest.mark.it("Latest sales for user")
# def test_latest():
#     app = Flask("IntegrationTest")
#     with app.client():
#         load_dotenv()
#         result = get_user_sales_latest(7)
#         result_list = result.json
#         assert len(result_list) == 5
#         assert result_list[0]["transaction_ts"] == "Mon, 23 Jan 2023 10:08:26 GMT"
#         assert result_list[4]["product_title"] == "Refined Steel Sausages"
#         err = result = get_user_sales_latest(87)
#         assert err.json == {"user_id": 87, "query_error": "User does not exist"}
