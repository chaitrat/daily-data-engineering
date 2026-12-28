CREATE TABLE customers (customer_id INTEGER, name VARCHAR);
INSERT INTO customers VALUES (1, 'Asha'), (2, 'Ben'), (3, 'Carla'), (4, 'Dev');

CREATE TABLE orders (order_id INTEGER, customer_id INTEGER, order_date DATE, amount DECIMAL(10, 2));
INSERT INTO orders VALUES
    (101, 1, DATE '2026-12-02', 12.50),
    (102, 1, DATE '2026-12-15', 8.00),
    (103, 2, DATE '2026-11-28', 20.00),  -- Ben ordered, but not in December
    (104, 3, DATE '2026-12-20', 5.75);   -- Dev has never ordered
