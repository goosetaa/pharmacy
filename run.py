import sqlite3

def connect_db():
    return sqlite3.connect('pharmacy.db')

def list_medicines():
    connection = connect_db()
    cursor = connection.cursor()
    
    print("\n--- CURRENT INVENTORY ---")
    print(f"{'BARCODE':<10} {'NAME':<20} {'TYPE':<10} {'EXPIRY':<10} {'STOCK'}")
    print("-" * 65)
    
    cursor.execute("SELECT barcode, name, type, expiry_date, quantity FROM medicines")
    records = cursor.fetchall()
    
    for row in records:
        print(f"{row[0]:<10} {row[1]:<20} {row[2]:<10} {row[3]:<10} {row[4]}")
    
    connection.close()

def add_medicine():
    connection = connect_db()
    cursor = connection.cursor()
    
    print("\n--- ADD NEW MEDICINE ---")
    try:
        b_code = input("Barcode: ")
        m_name = input("Medicine Name: ")
        m_type = input("Type (Tablet/Syrup/Cream): ")
        exp_date = input("Expiry Date (YYYY-MM): ")
        qty = int(input("Quantity: "))
        
        query = "INSERT INTO medicines (barcode, name, type, expiry_date, quantity) VALUES (?, ?, ?, ?, ?)"
        cursor.execute(query, (b_code, m_name, m_type, exp_date, qty))
        connection.commit()
        print(" Medicine added successfully.")
        
    except Exception as error:
        print(" Error occurred:", error)
    finally:
        connection.close()

def search_medicine():
    connection = connect_db()
    cursor = connection.cursor()
    
    search_term = input("\nEnter Medicine Name or Barcode: ")
    
    query = "SELECT * FROM medicines WHERE name LIKE ? OR barcode LIKE ?"
    param = f"%{search_term}%"
    
    cursor.execute(query, (param, param))
    result = cursor.fetchone()
    
    if result:
        print(f"\n FOUND: {result[2]} ({result[3]})") 
        print(f" Stock: {result[5]} units")
        print(f" Expiry: {result[4]}")
    else:
        print(" No medicine found.")
        
    connection.close()

def update_stock():
    connection = connect_db()
    cursor = connection.cursor()
    
    print("\n--- UPDATE STOCK ---")
    target_barcode = input("Enter Barcode to Update: ")
    
    try:
        new_quantity = int(input("New Quantity: "))
        
        query = "UPDATE medicines SET quantity = ? WHERE barcode = ?"
        cursor.execute(query, (new_quantity, target_barcode))
        
        if cursor.rowcount > 0:
            connection.commit()
            print(" Stock updated successfully.")
        else:
            print(" Barcode not found.")
            
    except ValueError:
        print(" Please enter a valid number.")
    finally:
        connection.close()

if __name__ == "__main__":
    while True:
        print("\n===  PHARMACY WAREHOUSE SYSTEM ===")
        print("1. List Inventory ")
        print("2. Add Medicine ")
        print("3. Search Medicine ")
        print("4. Update Stock ")
        print("5. Exit ")
        
        choice = input("Select an option (1-5): ")
        
        if choice == '1':
            list_medicines()
        elif choice == '2':
            add_medicine()
        elif choice == '3':
            search_medicine()
        elif choice == '4':
            update_stock()
        elif choice == '5':
            print("Exiting system...")
            break
        else:
            print("Invalid selection.")