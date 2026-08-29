import sqlite3

connection =sqlite3.connect("Inventor.db")
cursor  = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""DROP TABLE IF EXISTS Products""")
cursor.execute("""DROP TABLE IF EXISTS Suppliers""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Suppliers(
        SupplierID INTEGER PRIMARY KEY AUTOINCREMENT,
        SupplierName TEXT NOT NULL,
        PhoneNumber TEXT NOT NULL );
 """)
print("---Insert at least 8 suppliers.---")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Products(
        ProductID INTEGER PRIMARY KEY AUTOINCREMENT,
        ProductName TEXT NOT NULL,
        Quantity  INTEGER NOT NULL,
        SupplierID INTEGER,

        FOREIGN KEY(SupplierID) REFERENCES Suppliers(SupplierID) );
""")

print("---Insert at least 8 suppliers.---")

retailers = [
    ('Ade', '070656'),
    ('Felix', '097389'),
    ('Mofe', '078456'),
    ('Olamide', '098763'),
    ('Bayo', '089356'),
    ('Barry', '081712'),
    ('West', '093454'),
    ('Obaloluwa','091456')
]
cursor.executemany("""
    INSERT OR IGNORE INTO Suppliers(SupplierName, PhoneNumber)
    VALUES(?,?)
    """,retailers)  

print("---Insert at least 15 products.---")

produce = [
    ('Milo', '10', 1),
    ('Peak', '12', 2),
    ('Cadbury', '14', 3),
    ('TC', '16', 2),
    ('Oreos', '18', 1),
    ('Phocus','20', 2),
    ('Kuls', '22',  3),
    ('Gars', '24', 2),
    ('Sugs', '26', 3),
    ('Sausage', '28', 4),
    ('Buns', '30', 5),
    ('Cinnamon', '30', 6),
    ('Doughnut', '32', 7),
    ('Suya', '34', 8),
    ('Noodles', '36', 6) 
]
cursor.executemany("""
    INSERT OR IGNORE INTO Products(ProductName, Quantity, SupplierID)
    VALUES(?,?,?)
    """,produce) 

print("---Display every supplier.---")

cursor.execute("""
    SELECT * FROM Suppliers
    """)

for row in cursor.fetchall():
    print(f" 'SupplierID:' {row[0]} | 'SuppliersName:' {row[1]} | 'PhoneNumber:' {row[2]}")
print()

print("---Display every product.---")

cursor.execute("""
    SELECT * FROM Products
    """)

for row in cursor.fetchall():
    print(f" 'ProductsID:' {row[0]} | 'Products:' {row[1]} | 'Quantity:' {row[2]} | 'SupplierID:' {row[3]}")
print()
print("---Display products whose quantity is greater than 20.---")

cursor.execute("""
    SELECT ProductName, Quantity
    FROM Products
    WHERE Quantity > 20;
    
    """)
for row in cursor.fetchall():
    print(f"Products {row[0]} ~ Quantity {row[1]}")
print()
print("---Use an INNER JOIN to display like: 'Rice is supplied by ABC Foods.'---")

cursor.execute("""
    SELECT Products.ProductName || ' is  supplied by ' || Suppliers.SupplierName || '.'
    FROM PRODUCTS
    INNER JOIN Suppliers ON Products.SupplierID = Suppliers.SupplierID;
""")

for row in cursor.fetchall():
    print(row[0])
print()

# H. Add a new column called UnitPrice to Products.

cursor.execute("""
    ALTER TABLE Products ADD COLUMN UnitPrice INTEGER 
""")

# I.Rename ProductName to ItemName.

cursor.execute("""
    ALTER TABLE Products RENAME COLUMN ProductName TO ItemName
""")

# J. Update the prices of all products at once.

cursor.execute("""
    UPDATE Products SET UnitPrice  = 25;   
""")

print("---Calculate the Revenue generated for the supermarket---")

cursor.execute("""SELECT(SUM(Quantity * UnitPrice)) FROM Products""")
rev_gen = cursor.fetchone()[0]
print(f"Amount of revenue generated is {rev_gen}")

print()

# L . Delete one product.

cursor.execute("""
    DELETE FROM Products
    WHERE ItemName = 'Milo';
""")

print("---Print the total number of products.---")

cursor.execute("""SELECT COUNT(*) FROM Products""")
total_prod = cursor.fetchone()[0]
print(f"Total numnber of Products is {total_prod} ")

print()
print("---Print the total number of suppliers.---")

cursor.execute("""SELECT COUNT(*) FROM Suppliers""")
total_sups = cursor.fetchone()[0]
print(f"Total numnber of Suppliers is {total_sups} ")
print()
connection.commit()
connection.close()

print("Successful")