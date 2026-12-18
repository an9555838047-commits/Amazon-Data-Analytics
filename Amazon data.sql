-- Total revenue.
Select ROUND(
SUM(quantity * unit_price*(1-discount_percent/100)
),2
) AS total_revenue
FROM amazon_cleaned_data_3;

-- Total number of orders.
SELECT order_status,
COUNT(*)AS total_orders
FROM amazon_cleaned_data_3
GROUP BY order_status;

-- Top 10 selling products.
SELECT product_name,
SUM(quantity) AS quantity_sold
FROM amazon_cleaned_data_3
GROUP BY product_name
ORDER BY quantity_sold DESC
LIMIT 10;

-- Revenue by product category.
SELECT category,
SUM(quantity*unit_price) AS Item_sold
FROM amazon_cleaned_data_3
GROUP BY category
ORDER BY Item_sold DESC;

-- Orders by city.
SELECT city,
COUNT(order_id)AS Total_Orders
FROM amazon_cleaned_data_3
GROUP by city
ORDER BY Total_Orders DESC;

-- Monthly revenue trends.
SELECT 
MONTH(order_date)AS month_no,
MONTHNAME(order_date)AS month_name,
ROUND( 
SUM(
quantity*unit_price * (1-discount_percent/100)
),2
)AS revenue
FROM amazon_cleaned_data_3
WHERE order_status NOT IN('cancelled', 'unavailable')
GROUP BY MONTH(order_date), MONTHNAME(order_date)
ORDER BY MONTH(order_date);

-- Order status distribution.
SELECT order_status,
Count(*) AS order_Status_Distribution
FROM amazon_cleaned_data_3
GROUP BY order_status
ORDER BY order_Status_Distribution DESC;

-- Most popular payment method.
SELECT payment_method,
COUNT(*) AS Total_orders
FROM amazon_cleaned_data_3
GROUP BY payment_method
ORDER BY Total_orders DESC
LIMIT 1;