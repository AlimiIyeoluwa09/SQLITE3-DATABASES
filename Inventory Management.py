import sqlite3

connection = sqlite3.connect("Supermarket.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Suppliers (
        SupplierID INTEGER PRIMARY KEY AUTOINCREMENT,
        SupplierName TEXT NOT NULL,
        PhoneNumber TEXT UNIQUE NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Products (
        ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
        ProductName TEXT NOT NULL,
        Quantity INTEGER NOT NULL,
        SupplierID INTEGER,
        FOREIGN KEY (SupplierID) REFERENCES Suppliers(SupplierID)
    )
""")
connection.commit()

suppliers_data = [
    ("ABC Foods", "08011112222"),
    ("Global Imports", "08022223333"),
    ("Fresh Farms", "08033334444"),
    ("Mega Logistics", "08044445555"),
    ("Prime Distributors", "08055556666"),
    ("Supreme Goods", "08066667777"),
    ("City Wide Supplies", "08077778888"),
    ("Apex Trading", "08088889999")
]
cursor.executemany("INSERT OR IGNORE INTO Suppliers (SupplierName, PhoneNumber) VALUES (?, ?)", suppliers_data)

products_data = [
    ("Rice", 50, 1),
    ("Beans", 15, 1),
    ("Garri", 30, 3),
    ("Yams", 10, 3),
    ("Tomatoes", 25, 3),
    ("Pasta", 40, 2),
    ("Noodles", 60, 2),
    ("Vegetable Oil", 18, 5),
    ("Sugar", 22, 5),
    ("Salt", 55, 6),
    ("Milk", 12, 4),
    ("Milo", 19, 4),
    ("Juice", 35, 7),
    ("Biscuit", 80, 8),
    ("Soap", 45, 8)
]
cursor.executemany("INSERT OR IGNORE INTO Products (ProductName, Quantity, SupplierID) VALUES (?, ?, ?)", products_data)
connection.commit()

cursor.execute("SELECT * FROM Suppliers")
for row in cursor.fetchall():
    print(f"Supplier ID: {row[0]} | Name: {row[1]} | Phone: {row[2]}")

cursor.execute("SELECT * FROM Products")
for row in cursor.fetchall():
    print(f"Product ID: {row[0]} | Item: {row[1]} | Quantity: {row[2]} | Supplier ID: {row[3]}")

cursor.execute("SELECT ProductName, Quantity FROM Products WHERE Quantity > 20")
for row in cursor.fetchall():
    print(f"Item: {row[0]} has a quantity of {row[1]}")

cursor.execute("""
    SELECT Products.ProductName, Suppliers.SupplierName 
    FROM Products 
    INNER JOIN Suppliers ON Products.SupplierID = Suppliers.SupplierID
""")
for row in cursor.fetchall():
    print(f"{row[0]} is supplied by {row[1]}.")

try:
    cursor.execute("ALTER TABLE Products ADD COLUMN UnitPrice REAL DEFAULT 0.0")
    connection.commit()
except sqlite3.OperationalError:
    pass

try:
    cursor.execute("ALTER TABLE Products RENAME COLUMN ProductName TO ItemName")
    connection.commit()
except sqlite3.OperationalError:
    pass

cursor.execute("UPDATE Products SET UnitPrice = 1500.0")
connection.commit()

cursor.execute("SELECT SUM(Quantity * UnitPrice) FROM Products")
total_revenue = cursor.fetchone()[0]
print(f"Total Potential Revenue: ₦{total_revenue:,.2f}")

cursor.execute("DELETE FROM Products WHERE ItemName = 'Soap'")
connection.commit()

cursor.execute("SELECT COUNT(*) FROM Products")
print(f"Total products: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM Suppliers")
print(f"Total suppliers: {cursor.fetchone()[0]}")

connection.close()