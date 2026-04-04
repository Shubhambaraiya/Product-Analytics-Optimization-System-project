--   Revenue Computation --
 
-- By Product --
select product_id,sum(unit_price*transaction_qty) as Revenue
from 2025_coffee_project
group by product_id
order by Revenue desc
;
select (sum(unit_price*transaction_qty)/count(distinct product_id)) as Efficeiency
from 2025_coffee_project;

-- by Product Category --
select product_type,round(sum(unit_price*transaction_qty),2)as Revenue
from 2025_coffee_project
group by product_type
order by Revenue desc
;

-- By Product Type -- 
select product_category,round(sum(unit_price*transaction_qty),2) as Revenue
from 2025_coffee_project
group by product_category
order by Revenue desc
;
