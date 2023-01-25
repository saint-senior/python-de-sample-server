sales_average_sql = """select
    s.id,
    s."productId",
    p.cost,
    u.id as user
from sales s
inner join products p on s."productId" = p.id
inner join users u on s."buyerId" = u.id
where u.id = :user_id;"""

query_strings = {
    "categories": "SELECT * from categories;",
    "products": "SELECT * from products;",
    "sales_average": sales_average_sql
}
