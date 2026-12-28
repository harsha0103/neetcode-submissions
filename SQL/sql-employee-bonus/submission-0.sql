-- Write your query below
with cte as (select a.name,b.bonus from employee a
    left join bonus b 
    on a.emp_id=b.emp_id)

select * from cte  where coalesce(bonus,0)<1000
