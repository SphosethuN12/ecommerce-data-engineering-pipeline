-- Calculate sales by month

SELECT
    strftime('%Y-%m', date) AS sales_month,
    SUM(line_total) AS monthly_revenue

FROM sales

GROUP BY sales_month

ORDER BY sales_month;
