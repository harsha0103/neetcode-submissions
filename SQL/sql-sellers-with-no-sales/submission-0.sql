-- Write your query below
with cte as (
    select seller_id  from orders  where EXTRACT(YEAR FROM sale_date)=2020
)
select seller_name from seller where seller_id not in (select * from cte) order by seller_name asc