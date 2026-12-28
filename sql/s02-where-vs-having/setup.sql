CREATE TABLE orders (order_id INTEGER, member VARCHAR, status VARCHAR, amount DECIMAL(10, 2));
INSERT INTO orders VALUES
    (201, 'Mia', 'completed', 60.00),
    (202, 'Mia', 'completed', 55.00),     -- two small orders that add up to 115
    (203, 'Omar', 'completed', 120.00),
    (204, 'Priya', 'completed', 70.00),
    (205, 'Priya', 'cancelled', 80.00),   -- must not count, so Priya stays at 70
    (206, 'Tom', 'completed', 75.00),
    (207, 'Tom', 'completed', 25.00);     -- exactly 100, which counts as "at least 100"
