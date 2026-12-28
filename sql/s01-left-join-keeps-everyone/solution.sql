-- Every customer, with their December 2026 order count (0 if none).
SELECT
    c.customer_id,
    c.name,
    COUNT(o.order_id) AS december_orders
FROM customers AS c
LEFT JOIN orders AS o
    ON c.customer_id = o.customer_id
    AND o.order_date >= DATE '2026-12-01'   -- in ON, not WHERE: this is the whole trick
    AND o.order_date < DATE '2027-01-01'
GROUP BY c.customer_id, c.name
ORDER BY c.customer_id;
