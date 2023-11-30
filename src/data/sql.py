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

query_strings = {
    "categories": "SELECT * from categories;",
    "products": products_sql,
    "product": product_id_sql,
    "sales_average": sales_average_sql,
    "users": users_sql
}
