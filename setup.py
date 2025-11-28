import sqlite3

def setup_database():
    connection = sqlite3.connect('pharmacy.db')
    cursor = connection.cursor()

    print("Connection established...")

    cursor.execute("DROP TABLE IF EXISTS medicines")

    create_table_query = """
    CREATE TABLE medicines (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        barcode TEXT NOT NULL UNIQUE,
        name TEXT NOT NULL,
        type TEXT NOT NULL,
        expiry_date TEXT NOT NULL,
        quantity INTEGER NOT NULL
    );
    """
    cursor.execute(create_table_query)
    print("Medicines table created successfully.")

    initial_data = [
       ('1001', 'Parol 500mg', 'Tablet', '2026-12', 483),
        ('1002', 'Aspirin', 'Tablet', '2025-08', 321),
        ('1003', 'Calpol Syrup', 'Syrup', '2024-11', 148),
        ('1004', 'Bepanthol', 'Cream', '2027-01', 84),
        ('1005', 'Sun Cream', 'Cream', '2026-09', 440),
        ('1006', 'Amoklavin 1000mg', 'Antibiotic', '2026-05', 40),
        ('1007', 'Majezik', 'Tablet', '2025-09', 120),
        ('1008', 'Supradyn Energy', 'Vitamin', '2026-11', 68),
        ('1009', 'Tylolhot', 'Sachet', '2025-03', 206),
        ('1010', 'Nexium 40mg', 'Tablet', '2027-02', 57),
        ('1011', 'Ventolin Inhaler', 'Spray', '2025-12', 32),
        ('1012', 'Voltaren Gel', 'Cream', '2026-06', 45),
        ('1013', 'Benical Cold', 'Tablet', '2026-01', 87),
        ('1014', 'Pharmaton', 'Vitamin', '2025-10', 78),
        ('1015', 'Dolorex', 'Tablet', '2026-08', 157),
        ('1016', 'Nurofen Cold', 'Tablet', '2026-04', 188),
        ('1017', 'Klavunat', 'Antibiotic', '2026-03', 36),
        ('1018', 'Largopen', 'Antibiotic', '2025-09', 61),
        ('1019', 'Prospan', 'Syrup', '2026-07', 90)
    ]
    
    cursor.executemany("INSERT INTO medicines (barcode, name, type, expiry_date, quantity) VALUES (?,?,?,?,?)", initial_data)
    connection.commit()
    print("Initial sample data added to inventory.")

    connection.close()

if __name__ == "__main__":
    setup_database()