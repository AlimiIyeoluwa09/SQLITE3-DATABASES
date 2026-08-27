import sqlite3

connection = sqlite3.connect("Boutique.db")
cursor = connection.cursor()


cursor.execute("""
    CREATE TABLE IF NOT EXISTS products(
        productID TEXT PRIMARY KEY,
        ProductName TEXT NOT NULL,
        UnitPrice INTEGER,
        AvailableQ INTEGER
    )
""")

prods = [
    ("P101", "Mens T-Shirt", 4500, 20),
    ("P102", "Womens suit dress", 90500, 30),
    ("P103", "Kids Socks", 500, 10),
    ("P104", "Unisex Loafers", 50000, 5),
    ("P105", "Anti-blu ray Glasses", 10000, 100)
] 
cursor.executemany("""
    INSERT OR IGNORE INTO Products
    VALUES (?, ?, ?, ?)
""", prods)

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Customers (

        CustomerID TEXT PRIMARY KEY,
        CustomerName TEXT NOT NULL,
        CustomerEmail TEXT UNIQUE,
        CustomerPhone TEXT UNIQUE,
        ProductBought TEXT,
        QuantityBought INTEGER,

        FOREIGN KEY (ProductBought) REFERENCES products (ProductID)
    )
""")
connection.commit()

cust = [
    ("C101", "Ajibade Adesire", "09067741210", "P104", 2),
    ("C102", "Bankole Karis", "09054866796", "P103", 5),
    ("C103", "Alimi Iye", "09054899996", "P102", 2),
    ("C103", "Felix Olamide", "09022899996", "P103", 2)
]
cursor.executemany("""
    INSERT OR IGNORE INTO Customers (CustomerID, CustomerName, CustomerPhone, ProductBought, QuantityBought)
    VALUES (?, ?, ?, ?, ?)
""", cust)


connection.commit()


# SELECTING FROM THE 2 TABLES
cursor.execute("""
    SELECT Customers.CustomerName, Customers.CustomerPhone, Customers.ProductBought, Products.ProductName, Products.unitPrice, Customers.QuantityBought
    FROM Customers INNER JOIN Products

    ON Products.ProductID = Customers.ProductBought
""")


for i in cursor.fetchall():
    print(i)



# Assignment: Total price of what a customer buys
# Research about ALTER TABLE & UPDATE TABLE

print("Connection successful")