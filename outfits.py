import tkinter as tk
from tkinter import ttk, messagebox

class Outfits(tk.Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)

        self.db = db

        #window settings
        self.title("My Outfits")
        self.geometry("850x750")

        #track the outfit being edited
        self.editing_item = None

        #creating the interface
        self.create_widgets()

    def create_widgets(self):
        #title
        tk.Label(self, text="My Outfits", font=("Arial", 22, "bold")).pack(pady=20)

        #outfit name
        tk.Label(self, text="Outfit Name:").pack()

        self.name_entry = tk.Entry(self, width=30)
        self.name_entry.pack(pady=5)

        #top
        tk.Label(self, text="Top:").pack()
        self.top_box = ttk.Combobox(self, values=["None"], state="readonly", width=27)
        self.top_box.pack(pady=5)
        self.top_box.set("None")

        #bottoms
        tk.Label(self, text="Bottoms:").pack()
        self.bottoms_box = ttk.Combobox(self, values=["None"], state="readonly", width=27)
        self.bottoms_box.pack(pady=5)
        self.bottoms_box.set("None")

        #shoes
        tk.Label(self, text="Shoes:").pack()
        self.shoes_box = ttk.Combobox(self, values=["None"], state="readonly", width=27)
        self.shoes_box.pack(pady=5)
        self.shoes_box.set("None")

        #outerwear
        tk.Label(self, text="Outerwear:").pack()
        self.outerwear_box = ttk.Combobox(self, values=["None"], state="readonly", width=27)
        self.outerwear_box.pack(pady=5)
        self.outerwear_box.set("None")

        #accessories
        tk.Label(self, text="Accessories:").pack()
        self.accessories_box = ttk.Combobox(self, values=["None"], state="readonly", width=27)
        self.accessories_box.pack(pady=5)
        self.accessories_box.set("None")

        #form buttons
        form_frame = tk.Frame(self)
        form_frame.pack(pady=10)

        tk.Button(form_frame, text="Save Outfit", command=self.save_outfit).pack(side="left", padx=5)
        tk.Button(form_frame, text="Clear Form", command=self.clear_form).pack(side="left", padx=5)

        #saved outfits title
        tk.Label(self, text="Saved Outfits", font=("Arial", 16, "bold")).pack(pady=10)

        #saved outfits table
        columns = ("name", "top", "bottoms", "shoes", "outerwear", "accessories")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=5, selectmode="browse")

        #column headings
        self.tree.heading("name", text="Outfit Name")
        self.tree.heading("top", text="Top")
        self.tree.heading("bottoms", text="Bottoms")
        self.tree.heading("shoes", text="Shoes")
        self.tree.heading("outerwear", text="Outerwear")
        self.tree.heading("accessories", text="Accessories")

        #column widths
        for column in columns:
            self.tree.column(column, width=110)

        self.tree.pack(padx=15,pady=10)

        #outfit action buttons
        actions_frame = tk.Frame(self)
        actions_frame.pack(pady=5)
        
        tk.Button(actions_frame, text="View Outfit", command=self.view_outfit).pack(side="left", padx=5)
        tk.Button(actions_frame, text="Edit Outfit", command=self.edit_outfit).pack(side="left", padx=5)
        tk.Button(actions_frame, text="Delete Outfit", command=self.delete_outfit).pack(side="left", padx=5)

        self.load_clothing_items()
        self.load_saved_outfits()

    def load_clothing_items(self):
        # retrieve all saved clothing from SQL
        clothes = self.db.get_clothing_items()

        tops = ["None"]
        bottoms = ["None"]
        shoes = ["None"]
        outerwear = ["None"]
        accessories = ["None"]

        for item in clothes:
            name = item["name"]
            category = item["category"]

            if category in ["Top", "Tops"]:
                tops.append(name)
            elif category in ["Bottoms", "Bottom"]:
                bottoms.append(name)
            elif category == "Shoes":
                shoes.append(name)
            elif category == "Outerwear":
                outerwear.append(name)
            elif category == "Accessories":
                accessories.append(name)

        # update the dropdown menus
        self.top_box["values"] = tops
        self.bottoms_box["values"] = bottoms
        self.shoes_box["values"] = shoes
        self.outerwear_box["values"] = outerwear
        self.accessories_box["values"] = accessories

    
    def load_saved_outfits(self):
        # clear the table before loading saved outfits
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Retrieve outfits from SQLite
        outfits = self.db.get_outfits()

        for outfit in outfits:
            values = (
                outfit["name"],
                outfit["top"],
                outfit["bottoms"],
                outfit["shoes"],
                outfit["outerwear"],
                outfit["accessories"]
            )

            self.tree.insert(
                "",
                "end",
                iid=str(outfit["id"]),
                values=values
            )


    def save_outfit(self):
        name = self.name_entry.get().strip()
        top = self.top_box.get()
        bottoms = self.bottoms_box.get()
        shoes = self.shoes_box.get()
        outerwear = self.outerwear_box.get()
        accessories = self.accessories_box.get()

        #validate outfit name
        if name == "":
            messagebox.showerror("Error", "Please enter an outfit name.")
            return
        
        #validate clothing selection
        if top == "None" and bottoms == "None" and shoes == "None" and outerwear == "None" and accessories == "None":
            messagebox.showerror("Error", "Please select at least one clothing item.")
            return
        
        #create outfit dictionary
        outfit = {"name": name,
                  "top": top,
                  "bottoms": bottoms,
                  "shoes": shoes,
                  "outerwear": outerwear,
                  "accessories": accessories}
        
        #outfit values
        values = (outfit["name"],
                  outfit["top"],
                  outfit["bottoms"],
                  outfit["shoes"],
                  outfit["outerwear"],
                  outfit["accessories"])
        
        # add or update the outfit in SQLite
        if self.editing_item is None:
            self.db.add_outfit(
                name, top, bottoms, shoes, outerwear, accessories
            )
            message = "Outfit saved successfully!"
        else:
            self.db.update_outfit(
                int(self.editing_item),
                name, top, bottoms, shoes, outerwear, accessories
            )
            message = "Outfit updated successfully!"

        # refresh the displayed outfits
        self.load_saved_outfits()
        self.clear_form()

        messagebox.showinfo("Success", message, parent=self)

        
    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.top_box.set("None")
        self.bottoms_box.set("None")
        self.shoes_box.set("None")
        self.outerwear_box.set("None")
        self.accessories_box.set("None")

        self.editing_item = None

    def view_outfit(self):
        selected = self.tree.selection()

        #check if an outfit is selected
        if not selected:
            messagebox.showerror("Error", "Please select an outfit.")
            return
        
        #retrieve selected outfit
        values = self.tree.item(selected[0], "values")

        #display outfit details
        details = f"Outfit Name: {values[0]}\n"
        details += f"Top: {values[1]}\n"
        details += f"Bottoms: {values[2]}\n"
        details += f"Shoes: {values[3]}\n"
        details += f"Outerwear: {values[4]}\n"
        details += f"Accessories: {values[5]}\n"

        messagebox.showinfo("Outfit Details", details)

    def edit_outfit(self):
        selected = self.tree.selection()

        #check if an outfit is selected
        if not selected:
            messagebox.showerror("Error", "Please select an outfit.")
            return
        
        #retrieve selected outfit
        self.editing_item = selected[0]
        values = self.tree.item(self.editing_item, "values")

        #load outfit into the form
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, values[0])

        self.top_box.set(values[1])
        self.bottoms_box.set(values[2])
        self.shoes_box.set(values[3])
        self.outerwear_box.set(values[4])
        self.accessories_box.set(values[5])

    def delete_outfit(self):
        selected = self.tree.selection()

        #check if an outfit is selected
        if not selected:
            messagebox.showerror("Error", "Please select an outfit to delete.")
            return
        
        #confirm deletion
        answer = messagebox.askyesno("Delete Outfit", "Are you sure you want to delete this outfit?")

        if answer:
            # delete from the SQLite database
            self.db.delete_outfit(int(selected[0]))

            # refresh the saved outfits table
            self.load_saved_outfits()

            if self.editing_item == selected[0]:
                self.clear_form()

            messagebox.showinfo(
                "Success",
                "Outfit deleted successfully.",
                parent=self
            )

            


if __name__ == "__main__":
    root = tk.Tk()
    Outfits(root)
    root.mainloop()