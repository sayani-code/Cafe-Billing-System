import tkinter as tk

# Menu
menu = {
    'Coffee': 80,
    'Cappuccino': 120,
    'Latte': 130,
    'Tea': 50,
    'Burger': 120,
    'Pasta': 180,
    'Brownie': 110
}

total_price = 0

# Function to add item
def add_item():
    global total_price
    
    item = entry.get()
    
    if item in menu:
        price = menu[item]
        total_price += price
        result_label.config(text=f"Added: {item} (₹{price})")
    else:
        result_label.config(text="Item not available")
    
    entry.delete(0, tk.END)

# Function to show total
def show_total():
    total_label.config(text=f"Total: ₹{total_price}")

# Main window
root = tk.Tk()
root.title("Cafe Billing System")
root.geometry("350x300")

# Title
tk.Label(root, text="Cafe Menu", font=("Arial", 16)).pack()

# Menu display
menu_text = ""
for item, price in menu.items():
    menu_text += f"{item} - ₹{price}\n"

tk.Label(root, text=menu_text).pack()

# Entry box
entry = tk.Entry(root)
entry.pack(pady=5)

# Buttons
tk.Button(root, text="Add Item", command=add_item).pack(pady=5)
tk.Button(root, text="Show Total", command=show_total).pack(pady=5)

# Output labels
result_label = tk.Label(root, text="")
result_label.pack()

total_label = tk.Label(root, text="")
total_label.pack()

# Run app
root.mainloop()