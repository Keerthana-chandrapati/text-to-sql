import sqlite3

con = sqlite3.connect("shop.db")
con.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
CREATE TABLE customers(id INTEGER PRIMARY KEY, name TEXT, city TEXT);
CREATE TABLE orders(id INTEGER PRIMARY KEY,
                    customer_id INTEGER REFERENCES customers(id),
                    product TEXT, amount REAL, order_date TEXT);
INSERT INTO customers VALUES
 (1,'Asha','Guntur'),(2,'Ravi','Vijayawada'),(3,'Meena','Hyderabad');
INSERT INTO orders VALUES
 (1,1,'Laptop',55000,'2026-10-05'),
 (2,2,'Phone',18000,'2026-11-12'),
 (3,1,'Mouse',700,'2026-11-20'),
 (4,3,'Monitor',12000,'2026-12-02');
""")
con.commit()
con.close()
print("shop.db created")
