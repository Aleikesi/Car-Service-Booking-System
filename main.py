import tkinter as tk
from tkinter import messagebox, ttk
from database import save_customer, get_all_customers, update_customer, delete_customer

window =  tk.Tk()
window.title("Car Service Booking System")
window.geometry('800x600')

label = tk.Label(window, font=("Times New Roman", 20, "bold"), text="Welcome to Car Service  Manager")
label.pack(expand=True)

button_frame = tk.Frame(window)
button_frame.pack(pady=20)

def open_customer_window():


    customer_window = tk.Toplevel(window)
    customer_window.title("Customer Management")
    customer_window.geometry('800x600')
    label = tk.Label(customer_window, font=("Times New Roman", 18, "bold"), text="Customer Management System")
    label.pack(pady=20)
    customer_name_label = tk.Label(customer_window, font=("Times New Roman", 12, "bold"), text="Customer Name:")
    customer_name_label.pack(pady=5)
    customer_name_entry = tk.Entry(customer_window, width = 30)
    customer_name_entry.pack(pady=5)
    phone_number_label = tk.Label(customer_window, font=("Times New Roman", 12, "bold"), text="Phone Number:")
    phone_number_label.pack(pady=5)
    phone_number_entry = tk.Entry(customer_window, width = 30)
    phone_number_entry.pack(pady=5)

    button_frame = tk.Frame(customer_window)
    button_frame.pack(pady=20)

    def add_customer():
        name = customer_name_entry.get()
        phone = phone_number_entry.get()
        if not name.strip():
            messagebox.showwarning("Warning", "Please enter customer name.")
            return
        if not phone.strip():
            messagebox.showwarning("Warning", "Please enter phone number.")
            return

        save_customer(name, phone)
        messagebox.showinfo("Success", "Customer saved successfully.")

        refresh_customers()

        customer_name_entry.delete(0, tk.END)
        phone_number_entry.delete(0, tk.END)

    add_customer_button = tk.Button(customer_window, text="Add Customer", command=add_customer)
    add_customer_button.pack(pady=5)

    customer_data = ttk.Treeview(customer_window, columns=("ID", "Name", "Phone"), show="headings")
    customer_data.heading("ID", text="Customer ID")
    customer_data.heading("Name", text="Customer Name")
    customer_data.heading("Phone", text="Customer Phone Number")
    customer_data.column("ID", width=100, anchor="center")
    customer_data.column("Name", width=250, anchor="center")
    customer_data.column("Phone", width=250, anchor="center")
    customer_data.pack(pady=10)


    def refresh_customers():
        item = customer_data.get_children()
        for i in item:
            customer_data.delete(i)

        record = get_all_customers()
        for Customer in record:
            customer_data.insert("", "end", values = Customer)

    refresh_customers()

    def select_customer():
        selected = customer_data.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a customer.")
            return

        customer_info = customer_data.item(selected[0], "values")
        customer_name_entry.delete(0, tk.END)
        customer_name_entry.insert(0, customer_info[1])
        phone_number_entry.delete(0, tk.END)
        phone_number_entry.insert(0, customer_info[2])
        print(customer_info[0])


    select_button = tk.Button(button_frame, text="Select Customer", command=select_customer)
    select_button.pack(side=tk.LEFT, padx=10)

    def edit_customer():
        selected = customer_data.selection()

        if not selected:
            messagebox.showwarning("Warning", "Please select a customer.")
            return

        customer_info = customer_data.item(selected[0], "values")
        customer_id = customer_info[0]

        name = customer_name_entry.get()
        phone = phone_number_entry.get()

        if not name.strip():
            messagebox.showwarning("Warning", "Please enter customer name.")
            return
        if not phone.strip():
            messagebox.showwarning("Warning", "Please enter phone number.")
            return
        update_customer(customer_id, name, phone)
        refresh_customers()
        messagebox.showinfo("Success", "Customer updated successfully.")
        customer_name_entry.delete(0, tk.END)
        phone_number_entry.delete(0, tk.END)

    edit_button = tk.Button(button_frame, text="Edit Customer", command=edit_customer)
    edit_button.pack(side=tk.LEFT, padx=10)

    def remove_customer():
        selected = customer_data.selection()

        if not selected:
            messagebox.showwarning("Warning", "Please select a customer.")
            return

        customer_info = customer_data.item(selected[0], "values")
        customer_id = customer_info[0]

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this customer?")
        if confirm:
            delete_customer(customer_id)
            refresh_customers()
            messagebox.showinfo("Success", "Customer deleted successfully.")

    remove_button = tk.Button(button_frame, text="Remove Customer", command=remove_customer)
    remove_button.pack(side=tk.LEFT, padx=10)


customer_button = tk.Button(button_frame, text="Customer Management", command=open_customer_window)
customer_button.pack(pady=10)

appointment_button =  tk.Button(button_frame, text="Appointment Management")
appointment_button.pack(pady=10)

order_button =  tk.Button(button_frame, text="Service Orders")
order_button.pack(pady=10)

window.mainloop()