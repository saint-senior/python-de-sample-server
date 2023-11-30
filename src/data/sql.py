"""Contains SQL queries for routes."""
sales_average_sql = """select
    s.id,
    s."productId",
    p.cost,
    u.id as user
from sales s
inner join products p on s."productId" = p.id
inner join users u on s."buyerId" = u.id
where u.id = :user_id;"""

products_sql = """select
p.id,
p.title,
p.description,
p.cost,
c.name as category
from products p
inner join categories c on p."categoryId" = c.id;"""

product_id_sql = """select
p.id,
p.title,
p.description,
p.cost,
c.name as category
from products p
inner join categories c on p."categoryId" = c.id
where p.id = :product_id;"""

users_sql = """select id, first_name, last_name from users
order by id;"""

user_sales_sql = """select
s."buyerId" as user_id,
s.id as sales_id,
s."productId" as product_id,
s.transaction_ts,
p.title as product_title,
p.cost as cost,
c.name as category
from sales s
inner join products p on s."productId" = p.id
inner join categories c on p."categoryId" = c.id
where s."buyerId" = :user_id and transaction_ts > :date_from
and transaction_ts < :date_to
order by transaction_ts;
"""

latest_sales_sql = """select
s."buyerId" as user_id,
s.id as sales_id,
s."productId" as product_id,
s.transaction_ts,
p.title as product_title,
p.cost as cost,
c.name as category
from sales s
inner join products p on s."productId" = p.id
inner join categories c on p."categoryId" = c.id
where s."buyerId" = :user_id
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
