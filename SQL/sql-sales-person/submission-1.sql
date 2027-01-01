-- Write your query below
with cte as (

    select o.sales_id,c.name from orders o
    left join company c 
    on o.com_id=c.com_id
    where c.name='CRIMSON'
)


select a.name from sales_person a 
where a.sales_id not in (select sales_id from cte )

