from sqlalchemy import create_engine, text

def create_sample_db():
    engine = create_engine("sqlite:///sales.db")
    
    with engine.connect() as conn:
        # Tables banao
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT,
                city TEXT,
                email TEXT
            )
        """))
        
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT,
                category TEXT,
                price REAL
            )
        """))
        
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                total_amount REAL,
                order_date TEXT
            )
        """))
        
        # Sample data daalo
        conn.execute(text("""
            INSERT OR IGNORE INTO customers VALUES
            (1, 'Rahul Sharma', 'Mumbai', 'rahul@email.com'),
            (2, 'Priya Singh', 'Delhi', 'priya@email.com'),
            (3, 'Amit Kumar', 'Bangalore', 'amit@email.com'),
            (4, 'Sneha Patel', 'Pune', 'sneha@email.com'),
            (5, 'Rohit Verma', 'Chennai', 'rohit@email.com')
        """))
        
        conn.execute(text("""
            INSERT OR IGNORE INTO products VALUES
            (1, 'Laptop', 'Electronics', 45000),
            (2, 'Phone', 'Electronics', 15000),
            (3, 'Headphones', 'Electronics', 3000),
            (4, 'Desk', 'Furniture', 8000),
            (5, 'Chair', 'Furniture', 5000)
        """))
        
        conn.execute(text("""
            INSERT OR IGNORE INTO orders VALUES
            (1, 1, 1, 2, 90000, '2024-01-15'),
            (2, 2, 2, 3, 45000, '2024-01-20'),
            (3, 3, 3, 5, 15000, '2024-02-01'),
            (4, 1, 4, 1, 8000,  '2024-02-10'),
            (5, 4, 1, 1, 45000, '2024-02-15'),
            (6, 5, 2, 2, 30000, '2024-03-01'),
            (7, 2, 5, 3, 15000, '2024-03-05'),
            (8, 3, 1, 1, 45000, '2024-03-10')
        """))
        
        conn.commit()
    
    print("Database ready!")
    return engine

if __name__ == "__main__":
    create_sample_db()
