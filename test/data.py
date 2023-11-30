"""Data for test cases."""
categories_result = [
    {
        "id": 1,
        "name": "Baby"
    },
    {
        "id": 2,
        "name": "Movies"
    }
]


products_results = [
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

products_expected = [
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

users_results = [
    {
		"id" : 5,
		"first_name" : "Afton",
		"last_name" : "Hauck"
	},
	{
		"id" : 3,
		"first_name" : "Marcelino",
		"last_name" : "Bergnaum"
	},
	{
		"id" : 7,
		"first_name" : "John",
		"last_name" : "Smith"
	}
]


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


single_sale = [
    {'id': 1, 'productId': 1, 'cost': 101.0, 'user': '10'}
]

multiple_sales = [
    {'id': 1, 'productId': 1, 'cost': 125.0, 'user': '10'},
    {'id': 1, 'productId': 1, 'cost': 65.0, 'user': '10'},
    {'id': 1, 'productId': 1, 'cost': 97.0, 'user': '10'}
]

user_sales_results = [
    {
		"user_id" : 7,
		"sales_id" : 408,
		"product_id" : 5,
		"transaction_ts" : "2022-10-02T23:31:41.853Z",
		"product_title" : "Bespoke Frozen Salad",
		"cost" : 488.000000000000000000000000000000,
		"category" : "Clothing"
	},
	{
		"user_id" : 7,
		"sales_id" : 373,
		"product_id" : 9,
		"transaction_ts" : "2022-10-06T11:34:50.096Z",
		"product_title" : "Bespoke Wooden Bike",
		"cost" : 393.000000000000000000000000000000,
		"category" : "Garden"
	}
]
