# main.py
from tkinter import *
from tkinter import messagebox
from inventory import products, Product
from report import generate_report

def add_item():
    name = entry_name.get()
    try:
        price = float(entry_price.get())
        qty = int(entry_qty.get())
        products.append(Product(name, price, qty))
        listbox.insert(END, f"{name} - ${price:.2f} x {qty}")
        entry_name.delete(0, END)
        entry_price.delete(0, END)
        entry_qty.delete(0, END)
    except ValueError:
        messagebox.showerror("Error", "Please enter valid price and quantity!")

def delete_item():
    selected = listbox.curselection()
    if selected:
        index = selected[0]
        listbox.delete(index)
        del products[index]
    else:
        messagebox.showwarning("Warning", "Select a product to delete!")

def show_total():
    if not products:
        messagebox.showwarning("No Items", "Please add products first!")
        return
    total = sum(p.price * p.qty for p in products)
    messagebox.showinfo("Total", f"Total Price: ${total:.2f}")

def show_report():
    top = Toplevel()
    top.title("Small Shop Management Report")
    text = Text(top, width=50, height=15)
    text.pack()
    text.insert(END, "Sales Report Summary\n\n")
    text.insert(END, generate_report())

    Button(top, text="Save Report").pack(side=LEFT, padx=5)
    Button(top, text="Export to Excel").pack(side=LEFT, padx=5)
    Button(top, text="Close", command=top.destroy).pack(side=LEFT, padx=5)

root = Tk()
root.title("Small Shop Management")

Label(root, text="Product Name").grid(row=0, column=0)
Label(root, text="Price").grid(row=1, column=0)
Label(root, text="Quantity").grid(row=2, column=0)

entry_name = Entry(root)
entry_price = Entry(root)
entry_qty = Entry(root)

entry_name.grid(row=0, column=1)
entry_price.grid(row=1, column=1)
entry_qty.grid(row=2, column=1)

Button(root, text="Add", command=add_item).grid(row=3, column=0)
Button(root, text="Delete", command=delete_item).grid(row=3, column=1)
Button(root, text="Total", command=show_total).grid(row=3, column=2)
Button(root, text="Report", command=show_report).grid(row=4, column=1)

listbox = Listbox(root, width=40)
listbox.grid(row=5, column=0, columnspan=3)

root.mainloop()
