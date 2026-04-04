-- Revenue Contribution Analysis -- 

-- Total Revenue by Product 
select product_id,sum(unit_price*transaction_qty) as Revenue
from 2025_coffee_project
group by product_id
order by Revenue desc
;

-- Total Revenue share(%) by product

with Total as
(select sum(transaction_qty*unit_price) as Total_revenue
from 2025_coffee_project)
select  product_id,sum(transaction_qty*unit_price) as Revenue,
round((sum(transaction_qty*unit_price)/(select Total_revenue from Total))*100,2) as Shares_percentage
from 2025_coffee_project
group by product_id
order by Shares_percentage desc 
;

-- Compare Rank --
with Product_status as 
(select product_id,sum(transaction_qty) as Total_quantity,
sum(unit_price*transaction_qty) as Revenue
from 2025_coffee_project
group by product_id
)
select  product_id,
Total_quantity,
Revenue ,
rank() over(order by Total_quantity desc) as Quantity_wise_Rank,
rank() over(order by Revenue desc) as Revenue_Wise_Rank
from  Product_status
group by product_id
order by Quantity_wise_Rank
;

