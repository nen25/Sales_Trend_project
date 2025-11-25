DROP TABLE IF EXISTS orders;

CREATE TABLE orders (
    order_id INTEGER,
    order_date TEXT,
    amount REAL,
    product_id INTEGER
);
