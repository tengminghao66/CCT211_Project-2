import tkinter as tk
from tkinter import ttk, messagebox

#create wardrobe window and table
class WardrobeWindow(tk.Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.geometry("600x400")
        self.title("My Wardrobe")
        self.create_widgets()
        self.refresh_tree()

    def create_widgets(self):
        tk.Label(self, text="My Wardrobe", font=("Helvetica", 18, "bold italic")).pack(pady=10)
        columns = ["name", "category", "colour", "season"]
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=140, anchor="center")
        self.tree.pack(padx=25, pady=20, fill=tk.BOTH, expand=True)

    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        for item in self.db.get_clothing_items():
            self.tree.insert("", "end", values=(item["name"], item["category"], item["colour"], item["season"]))

if __name__ == "__main__":
    from database import WardrobeDatabase
    root = tk.Tk()
    WardrobeWindow(root, WardrobeDatabase())
    root.mainloop()
