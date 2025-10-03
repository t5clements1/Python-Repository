import sqlite3
# Connect to the SQLite database or create it if it doesn't exist
database = sqlite3.connect('store_inventory.db')

# Create a cursor object to interact with the database
cursor = database.cursor()

# Create the 'GROCERY' table if it doesn't exist
cursor.execute('''CREATE TABLE IF NOT EXISTS GROCERY (
    ProductID INTEGER PRIMARY KEY,
    ProductName TEXT,
    UnitPrice REAL,
    Quantity REAL
)''')

products = [(1, "Egg", 2.0, 23.0), (2, 'Milk', 4.0, 30.0), (3, 'Rice', 19.99, 10.0)]

# Insert data into the 'GROCERY' table
cursor.executemany('''
    INSERT OR REPLACE INTO GROCERY (ProductID, ProductName, UnitPrice, Quantity)
    VALUES (?, ?, ?, ?)
''', products)


# Commit the changes to the database
database.commit()

# Fetch and print all rows from the 'GROCERY' table
cursor.execute('SELECT * FROM GROCERY')
row = cursor.fetchall()
print(row)

# Fetch and print product names with UnitPrice between 1.0 and 5.0
cursor.execute('SELECT ProductName FROM GROCERY WHERE UnitPrice BETWEEN 1.0 AND 5.0')
milk_egg = cursor.fetchall()
print(milk_egg)

# Calculate the total value of products
cursor.execute('SELECT SUM(UnitPrice * Quantity) FROM GROCERY')
total_value = cursor.fetchall()
print(total_value)

# Close the cursor and the database connection
cursor.close()
database.close()




















