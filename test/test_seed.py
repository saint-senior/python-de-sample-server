from src.data.seed import get_data, construct_insert
import pytest
import os


@pytest.mark.describe("Seed")
@pytest.mark.it("Get data retrieves json data with two items")
def test_get_data():
    path = os.path.dirname(os.path.realpath(__file__))
    result = get_data("dummy1", path=path)
    expected = {"columns": "(id, name)", "values": ["(1, 'Alice')", "(2, 'Bob')"]}
    assert result == expected


@pytest.mark.describe("Seed")
@pytest.mark.it("Get data retrieves json data with more than two items")
def test_get_more_data():
    path = os.path.dirname(os.path.realpath(__file__))
    result = get_data("dummy2", path=path)
    expected = {
        "columns": '(id, "buyerId", "productId", transaction_ts)',
        "values": [
            "(2, 6, 1, '2022-12-31T18:00:23.660Z')",
            "(3, 1, 7, '2022-11-18T19:12:27.413Z')",
            "(4, 9, 8, '2022-10-23T22:23:54.615Z')",
        ],
    }
    assert result == expected


@pytest.mark.describe("Seed")
@pytest.mark.it("Construct insert makes valid insert statement")
def test_construct_insert():
    path = os.path.dirname(os.path.realpath(__file__))
    result = construct_insert("dummy2", path=path)
    expected = """insert into identifier(:table) (id, "buyerId", "productId", transaction_ts)
values
(2, 6, 1, '2022-12-31T18:00:23.660Z'),
(3, 1, 7, '2022-11-18T19:12:27.413Z'),
(4, 9, 8, '2022-10-23T22:23:54.615Z');"""
    assert result == expected
