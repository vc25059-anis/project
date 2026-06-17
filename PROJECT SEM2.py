from tkinter import *
from tkinter import messagebox

menu = {
    "Burger": 8,
    "Fries": 5,
    "Coffee": 4,
    "Tea": 3
}

orders = []


def add_order():
    food = food_var.get()
    qty = qty_entry.get()

    
    if qty == "":
        messagebox.showerror("Error", "Please enter quantity")
        return

    if not qty.isdigit():
        messagebox.showerror("Error", "Quantity must be a number")
        return

    qty = int(qty)

    if qty <= 0:
        messagebox.showerror("Error", "Quantity must be more than 0")
        return

    price = menu[food]
    total = price * qty

    order = f"{food} x{qty} = RM{total}"
    orders.append(order)

    order_listbox.insert(END, order)

    qty_entry.delete(0, END)


# Calculate total function
def calculate_total():
    total = 0

    # LOOP
    for item in orders:
        price = int(item.split("RM")[1])
        total += price

    total_label.config(text=f"Total: RM{total}")


# Save to file function (FILE HANDLING)
def save_receipt():
    file = open("receipt.txt", "w")

    file.write("===== CAFE RECEIPT =====\n")
    file.write("\n")

    # LOOP
    for item in orders:
        file.write(item + "\n")

    total = 0
    for item in orders:
        total += int(item.split("RM")[1])

    file.write("\n")
    file.write(f"TOTAL: RM{total}\n")

    file.close()

    messagebox.showinfo("Saved", "Receipt saved successfully!")

# ================= GUI =================

root = Tk()
root.title("Cafe Food Ordering System")
root.geometry("420x520")

# Title
Label(root, text="CAFE FOOD ORDERING SYSTEM",
      font=("Arial", 14, "bold")).pack(pady=10)

# Food selection
Label(root, text="Select Food").pack()

food_var = StringVar()
food_var.set("Burger")

OptionMenu(root, food_var, *menu.keys()).pack()

# Quantity
Label(root, text="Enter Quantity").pack()

qty_entry = Entry(root)
qty_entry.pack()

# Buttons
Button(root, text="Add Order", command=add_order).pack(pady=5)
Button(root, text="Calculate Total", command=calculate_total).pack(pady=5)

# Order list
order_listbox = Listbox(root, width=45, height=10)
order_listbox.pack(pady=10)

# Total label
total_label = Label(root, text="Total: RM0", font=("Arial", 12, "bold"))
total_label.pack(pady=5)

# Save receipt
Button(root, text="Save Receipt", command=save_receipt).pack(pady=10)

# Run app
root.mainloop()