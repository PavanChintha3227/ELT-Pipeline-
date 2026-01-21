CREATE TABLE clean_sales AS
SELECT
    order_id,
    date,
    product,
    quantity,
    price,
    quantity * price AS total_amount,
    region
FROM raw_sales
WHERE quantity > 0;
