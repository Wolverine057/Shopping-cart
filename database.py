import sqlite3

#Open database
conn = sqlite3.connect('database.db')

#Create table
conn.execute('''CREATE TABLE users 
		(userId INTEGER PRIMARY KEY, 
		password TEXT,
		email TEXT,
		firstName TEXT,
		lastName TEXT,
		address1 TEXT,
		address2 TEXT,
		zipcode TEXT,
		city TEXT,
		state TEXT,
		country TEXT, 
		phone TEXT
		)''')

conn.execute('''CREATE TABLE products
		(productId INTEGER PRIMARY KEY,
		name TEXT,
		price REAL,
		description TEXT,
		image TEXT,
		stock INTEGER,
		categoryId INTEGER,
		FOREIGN KEY(categoryId) REFERENCES categories(categoryId)
		)''')

conn.execute('''CREATE TABLE kart
		(userId INTEGER,
		productId INTEGER,
		FOREIGN KEY(userId) REFERENCES users(userId),
		FOREIGN KEY(productId) REFERENCES products(productId)
		)''')

conn.execute('''CREATE TABLE categories
		(categoryId INTEGER PRIMARY KEY,
		name TEXT
		)''')
conn.execute(''' INSERT OR IGNORE INTO users (email,password,
             firstname,lastname,city,country)
             VALUES('sample@example.com','sample',
             Sample','user','Testcity',
             'TestCountry')
             ''')
# ✅ Insert sample categories
conn.execute("INSERT OR IGNORE INTO categories (categoryId, name) VALUES (1, 'Electronics')")
conn.execute("INSERT OR IGNORE INTO categories (categoryId, name) VALUES (2, 'Clothing')")

# ✅ Insert sample products
conn.execute('''
INSERT OR IGNORE INTO products (name, price, description, image, stock, categoryId)
VALUES ('Laptop', 55000, 'High performance gaming laptop', 'laptop.jpg', 5, 1)
''')

conn.execute('''
INSERT OR IGNORE INTO products (name, price, description, image, stock, categoryId)
VALUES ('Smartphone', 25000, 'Latest smartphone with 5G', 'phone.jpg', 10, 1)
''')

conn.execute('''
INSERT OR IGNORE INTO products (name, price, description, image, stock, categoryId)
VALUES ('T-Shirt', 500, 'Cotton T-shirt, comfortable and stylish', 'tshirt.jpg', 20, 2)
''')

conn.commit()
conn.close()
print("Database setup completed")
