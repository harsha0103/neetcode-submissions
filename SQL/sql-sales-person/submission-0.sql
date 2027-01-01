-- Write your query below
with cte as (

    select sales_id from orders where com_id=1
)


select a.name from sales_person a 
where a.sales_id not in (select sales_id from cte )