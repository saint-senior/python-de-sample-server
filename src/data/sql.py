"""Contains SQL queries for routes."""
sales_average_sql = """select
    s.sales_id,
    s.product_id,
    p.product_cost as cost,
    u.user_id as user
from sales s
inner join products p on s.product_id = p.product_id
inner join users u on s.buyer_id = u.user_id
where u.user_id = :user_id;"""

products_sql = """select
p.product_id,
p.title,
p.description,
p.product_cost,
c.category_name as category
from products p
inner join categories c on p.category_id = c.category_id;"""

product_id_sql = """select
p.product_id,
p.title,
p.description,
p.product_cost,
c.category_name as category
from products p
inner join categories c on p.category_id = c.category_id
where p.product_id = :product_id;"""

users_sql = """select user_id, first_name, last_name from users
order by user_id;"""

user_sales_sql = """select
s.buyer_id as user_id,
s.sales_id as sales_id,
s.product_id as product_id,
s.transaction_ts,
p.title as product_title,
p.product_cost as cost,
c.category_name as category
from sales s
inner join products p on s.product_id = p.product_id
inner join categories c on p.category_id = c.category_id
where s.buyer_id = :user_id and transaction_ts > :date_from
and transaction_ts < :date_to
order by transaction_ts;
"""

latest_sales_sql = """select
s.buyer_id as user_id,
s.sales_id as sales_id,
s.product_id as product_id,
s.transaction_ts,
p.title as product_title,
p.product_cost as cost,
c.category_name as category
from sales s
inner join products p on s.product_id = p.product_id
inner join categories c on p.category_id = c.category_id
where s.buyer_id = :user_id
order by transaction_ts desc limit 5;
"""

query_strings = {
    "categories": "SELECT * from categories;",
    "products": products_sql,
    "product": product_id_sql,
    "sales_average": sales_average_sql,
    "users": users_sql,
    "user_sales": user_sales_sql,
    "latest_sales": latest_sales_sql,
}
