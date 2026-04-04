
-- Product Popularity Analysis -- 

--  Total Unit Sold Per Products -- 
select product_id, sum(transaction_qty) as Sold_per
from 2025_coffee_project
group by product_id;

-- Rank products by sales value
select product_id,dense_rank() over(order by sum(transaction_qty) desc) as Rank_per_unit,sum(transaction_qty)
from 2025_coffee_project
group by product_id;

-- Top Performer --
select product_id,sum(transaction_qty) as Sold_per
from 2025_coffee_project
group by product_id
order by Sold_per desc limit 1;
;

-- Bottom Performer -- 
select product_id,sum(transaction_qty) as Sold_per
from 2025_coffee_project
group by product_id
order by Sold_per asc limit 1;
;
