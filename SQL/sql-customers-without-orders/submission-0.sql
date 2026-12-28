-- Write your query below
select  name from customers where id not in (
    select a.id  from customers a inner join 
    orders b on a.id=b.customer_id
)