import sqlite3

def save_customer(name, phone):

    connect = sqlite3.connect("car_service.db")

    cursor = connect.cursor()

    cursor.execute("INSERT INTO Customers (name, phone) VALUES (?, ?)", (name, phone))

    connect.commit()

    connect.close()

def get_all_customers():

    connect = sqlite3.connect("car_service.db")

    cursor = connect.cursor()
    
    cursor.execute("SELECT * FROM Customers")

    records = cursor.fetchall()

    connect.close()

    return records

def update_customer(customer_id, name, phone):

    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()

    cursor.execute("""UPDATE Customers 
        SET name = ?, phone = ? 
        WHERE customer_id = ?""", (name, phone, customer_id))

    connect.commit()
    
    connect.close()

def delete_customer(customer_id):
    
    connect = sqlite3.connect("car_service.db")
        
    cursor = connect.cursor()

    cursor.execute("""DELETE FROM Customers
        WHERE customer_id = ?""", (customer_id,))

    connect.commit()
        
    connect.close()


def create_serviceTable():
    connect = sqlite3.connect("car_service.db)
                              
    cursor = connect.cursor()
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS Services 
        (service_id INTEGER PRIMARY KEY AUTOINCREMENT, 
        service_name TEXT NOT NULL,
        price REAL NOT NULL)""")
        
    connect.commit()
    
    connect.close()

def save_service(service_name, price):

    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    cursor.execute("INSERT INTO Services (service_name, 
price) VALUES (?,?)" (price, service_name))

    connect.commit()
    
    connect.close()

create_serviceTable()

def get_Services():

    connect = sqlite3.connect("car_service.db")
    
    cursor = connect.cursor()
    
    cursor.execute("SELECT * FROM Services")
    
    records = cursor.fetchall())
    
    connect.close()
    
    return records 

save_service("Oil Change", 49.99)
print(get_Services)




    
