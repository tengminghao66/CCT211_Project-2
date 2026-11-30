import tkinter as tk
from tkinter import ttk, messagebox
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

    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        items = self.db.get_clothing_items(category=self.category_filter.get(), colour=self.colour_filter.get(), season=self.season_filter.get())
        for item in items:
            self.tree.insert("", "end", iid=str(item["id"]), values=(item["name"], item["category"], item["colour"], item["season"]))

if __name__ == "__main__":
    from database import WardrobeDatabase
    root = tk.Tk()
    WardrobeWindow(root, WardrobeDatabase())
    root.mainloop()
