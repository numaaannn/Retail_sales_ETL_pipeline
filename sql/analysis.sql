-- Overall sales summary: one row for the whole dataset.
SELECT
    COUNT(*) AS transaction_count,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(AVG(sales), 2) AS average_transaction
FROM sales;

-- Sales total for each branch, highest first.
SELECT
    branch,
    ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY branch
ORDER BY total_sales DESC;

-- Transaction count and sales total for each payment method.
SELECT
    payment,
    COUNT(*) AS transaction_count,
    ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY payment
ORDER BY transaction_count DESC;

-- Sales and units sold for each product line.
SELECT
    product_line,
    ROUND(SUM(sales), 2) AS total_sales,
    SUM(quantity) AS units_sold
FROM sales
GROUP BY product_line
ORDER BY total_sales DESC;
