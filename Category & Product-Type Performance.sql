-- Category & Product-Type Performance --
-- Revenue shares by Category
with Total as 
(select sum(transaction_qty*unit_price) as Total_Revenue
from 2025_coffee_project)
select product_category,round(sum(transaction_qty*unit_price),2) as Revenue,
round((sum(transaction_qty*unit_price)/(select Total_Revenue from Total))*100,2) as Category_Wise_share
from 2025_coffee_project
group by product_category
order by Category_Wise_share desc;

-- Product type Contribution within each category -- 
SELECT 
    product_category,
    product_type,
    ROUND(SUM(transaction_qty * unit_price),2) AS revenue,
    ROUND(
        SUM(transaction_qty * unit_price) /
        SUM(SUM(transaction_qty * unit_price)) 
        OVER (PARTITION BY product_category) * 100,2
    ) AS contribution_percent
FROM 2025_coffee_project
GROUP BY product_category, product_type;


select product_category,round(sum(transaction_qty*unit_price),2) as Revenue
from 2025_coffee_project
group by product_category
order by Revenue desc;