import tkinter as tk
from tkinter import ttk, messagebox


class ClothingForm(tk.Toplevel):
    def __init__(self, parent, db, on_save=None, item_id=None):
        super().__init__(parent)

        self.db = db
        self.on_save = on_save
        self.item_id = item_id

        self.title("Add Clothing")
        self.geometry("450x400")

        # form title
        tk.Label(
            self,
            text="Add New Clothing",
            font=("Arial", 18, "bold")
        ).pack(pady=20)

        # clothing name
        tk.Label(self, text="Clothing Name:").pack()
        self.name_entry = tk.Entry(self, width=30)
        self.name_entry.pack(pady=5)

        # category
        tk.Label(self, text="Category:").pack()
        self.category_box = ttk.Combobox(
            self,
            values=["Top", "Bottoms", "Shoes", "Outerwear", "Accessories"],
            state="readonly",
            width=27
        )
        self.category_box.pack(pady=5)

        # colour
        tk.Label(self, text="Colour:").pack()
        self.colour_entry = tk.Entry(self, width=30)
        self.colour_entry.pack(pady=5)

        # season
        tk.Label(self, text="Season:").pack()
        self.season_box = ttk.Combobox(
            self,
            values=["Spring", "Summer", "Autumn", "Winter"],
            state="readonly",
            width=27
        )
        self.season_box.pack(pady=5)

        # save button
        tk.Button(
            self, 
            text="Save Clothing",
            command=self.save_clothing
        ).pack(pady=20)

        # fill the form when editing an existing item
        if self.item_id is not None:
            self.title("Edit Clothing")

            for clothing in self.db.get_clothing_items():
                if clothing["id"] == self.item_id:
                    self.name_entry.insert(0, clothing["name"])
                    self.category_box.set(clothing["category"])
                    self.colour_entry.insert(0, clothing["colour"])
                    self.season_box.set(clothing["season"])
                    break


    def save_clothing(self):
        name = self.name_entry.get().strip()
        category = self.category_box.get()
        colour = self.colour_entry.get().strip()
        season = self.season_box.get()

        # check if all fields are completed
        if not name or not category or not colour or not season:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all fields before saving.",
                parent=self
            )
            return

        # add new clothing or update existing clothing
        if self.item_id is None:
            self.db.add_item(name, category, colour, season)
            message = "Clothing item added successfully!"
        else:
            self.db.update_item(
                self.item_id, name, category, colour, season
            )
            message = "Clothing item updated successfully!"

        messagebox.showinfo(
            "Success",
            message,
            parent=self
        )

        # refresh wardrobe table
        if self.on_save:
            self.on_save()

        self.destroy()


