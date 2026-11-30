import tkinter as tk
from tkinter import ttk, messagebox

from clothing_form import ClothingForm
category = ["All", "Top", "Bottoms", "Shoes", "Outerwear", "Accessories"]
season = ["All", "Spring", "Summer", "Autumn", "Winter"]

#create wardrobe window and table
class WardrobeWindow(tk.Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.geometry("750x500")
        self.title("My Wardrobe")
        self.create_widgets()
        self.refresh_tree()

    def create_widgets(self):
        tk.Label(self, text="My Wardrobe", font=("Helvetica", 18, "bold italic")).pack(pady=10)
#filter bar
        filter_frame = tk.Frame(self)
        filter_frame.pack(pady=5)
        tk.Label(filter_frame, text="Category:").pack(side=tk.LEFT, padx=5)
        self.category_filter = ttk.Combobox(filter_frame, values=category, state="readonly", width=15)
        self.category_filter.set("All")
        self.category_filter.pack(side=tk.LEFT)
        self.category_filter.bind("<<ComboboxSelected>>", lambda event: self.refresh_tree())

        tk.Label(filter_frame, text="Season:").pack(side=tk.LEFT, padx=5)
        self.season_filter = ttk.Combobox(filter_frame, values=season, state="readonly", width=15)
        self.season_filter.set("All")
        self.season_filter.pack(side=tk.LEFT)
        self.season_filter.bind("<<ComboboxSelected>>", lambda event: self.refresh_tree())

        tk.Label(filter_frame, text="Colour:").pack(side=tk.LEFT, padx=5)
        self.colour_filter = tk.Entry(filter_frame, width=15)
        self.colour_filter.pack(side=tk.LEFT)
        self.colour_filter.bind("<KeyRelease>", lambda event: self.refresh_tree())

        #table
        columns = ["name", "category", "colour", "season"]
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=140, anchor="center")
        self.tree.pack(padx=25, pady=20, fill=tk.BOTH, expand=True)

        #buttons
        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)
        tk.Button(button_frame, text="Add", width=10, command=self.add_item).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Edit", width=10, command=self.edit_item).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Delete", width=10, command=self.delete_item).pack(side=tk.LEFT, padx=5)

    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        items = self.db.get_clothing_items(category=self.category_filter.get(), colour=self.colour_filter.get(), season=self.season_filter.get())
        for item in items:
            self.tree.insert("", "end", iid=str(item["id"]), values=(item["name"], item["category"], item["colour"], item["season"]))

    def get_selected_item_id(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select an item.")
            return None
        return int(selected[0])
    def add_item(self):
        clothing_form = ClothingForm(self, self.db, on_save=self.refresh_tree)

    def edit_item(self):
        item_id = self.get_selected_item_id()

        if item_id is not None:
            item = None

            # find the selected clothing item
            for clothing in self.db.get_clothing_items():
                if clothing["id"] == item_id:
                    item = clothing
                    break

            if item is not None:
                ClothingForm(
                    self,
                    self.db,
                    item_id=item_id,
                    on_save=self.refresh_tree
                )

    def delete_item(self):
        item_id = self.get_selected_item_id()
        if item_id is not None:
            confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?")
            if confirm:
                self.db.delete_item(item_id)
                self.refresh_tree()
        

if __name__ == "__main__":
    from database import WardrobeDatabase
    root = tk.Tk()
    WardrobeWindow(root, WardrobeDatabase())
    root.mainloop()
