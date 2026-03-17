import tkinter as tk
from tkinter import messagebox, ttk
# Import your existing backend functions
from cafe_backend import menu, process_order


class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("The Daily Grind Cafe")
        self.root.geometry("500x600")

        # Get the menu dictionary from your backend
        self.cafe_menu = menu()

        # --- UI Elements ---
        tk.Label(root, text="THE DAILY GRIND", font=(
            "Helvetica", 18, "bold")).pack(pady=10)

        # Name Input
        tk.Label(root, text="Customer Name:").pack()
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.pack(pady=5)

        # Phone Input
        tk.Label(root, text="Phone Number:").pack()
        self.phone_entry = tk.Entry(root, width=30)
        self.phone_entry.pack(pady=5)

        # Menu Selection
        tk.Label(root, text="Select Item:", font=(
            "Helvetica", 10, "bold")).pack(pady=10)
        self.item_var = tk.StringVar()
        self.menu_dropdown = ttk.Combobox(
            root, textvariable=self.item_var, state="readonly")
        self.menu_dropdown['values'] = list(self.cafe_menu.keys())
        self.menu_dropdown.pack(pady=5)

        # Order Button
        self.order_btn = tk.Button(root, text="Place Order", command=self.handle_order,
                                   bg="#4CAF50", fg="white", font=("Helvetica", 10, "bold"), padx=20)
        self.order_btn.pack(pady=20)

        # Receipt Area (Text Box)
        tk.Label(root, text="Receipt:").pack()
        self.receipt_text = tk.Text(
            root, height=10, width=40, state="disabled", bg="#f4f4f4")
        self.receipt_text.pack(pady=10)

    def handle_order(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        choice = self.item_var.get()

        # Simple Validation
        if not name or not phone or not choice:
            messagebox.showwarning("Input Error", "Please fill in all fields!")
            return

        if not phone.isdigit():
            messagebox.showerror(
                "Input Error", "Phone number must be digits only!")
            return

        # Redirect terminal output to our GUI box (Simplified approach)
        # Here we call your backend logic
        # Note: Since your process_order prints to console,
        # let's capture the result to show in GUI.

        try:
            # We call your backend function
            process_order(choice, self.cafe_menu, name, phone)

            # Show success message
            self.update_receipt_display(name, choice, self.cafe_menu[choice])
            messagebox.showinfo("Success", f"Order placed for {choice}!")

        except Exception as e:
            messagebox.showerror(
                "Database Error", f"Could not save order: {e}")

    def update_receipt_display(self, name, item, price):
        self.receipt_text.config(state="normal")
        self.receipt_text.delete('1.0', tk.END)
        receipt_content = f"CUSTOMER: {name}\nITEM: {item}\nTOTAL: ${price:.2f}\n\nCheck terminal for ID & DB logs."
        self.receipt_text.insert(tk.END, receipt_content)
        self.receipt_text.config(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
