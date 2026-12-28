-- Members whose completed orders add up to at least $100.
SELECT
    member,
    SUM(amount) AS total_spent
FROM orders
WHERE status = 'completed'      -- about one order, so it runs before grouping
GROUP BY member
HAVING SUM(amount) >= 100       -- about the member's total, so it runs after grouping
ORDER BY member;
