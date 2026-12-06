import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

class Outfits(tk.Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)

        self.db = db

        #window settings
        self.title("My Outfits")
        self.geometry("900x750")
        self.minsize(850, 720)

        #track the outfit being edited
        self.editing_item = None

        #creating the interface
        self.create_widgets()


    def create_widgets(self):
        # background
        self.configure(bg="#F7F3EE")

        # main heading
        tk.Label(
            self,
            text="My Outfits",
            font=("Arial", 22, "bold"),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(pady=(20, 5))

        tk.Label(
            self,
            text="Create and organize your favourite looks.",
            font=("Arial", 10),
            bg="#F7F3EE",
            fg="#70685F"
        ).pack(pady=(0, 15))

        # outfit form container
        form = tk.Frame(self, bg="#FFFFFF", padx=20, pady=12)
        form.pack(padx=35, fill="x")

        tk.Label(
            form,
            text="Create an Outfit",
            font=("Arial", 14, "bold"),
            bg="#FFFFFF",
            fg="#37312E"
        ).grid(row=0, column=0, columnspan=2,
               sticky="w", pady=(0, 10))

        # outfit name
        tk.Label(
            form,
            text="Outfit Name",
            bg="#FFFFFF",
            fg="#37312E",
            font=("Arial", 10)
        ).grid(row=1, column=0, sticky="w")

        self.name_entry = tk.Entry(
            form,
            font=("Arial", 10),
            relief="solid",
            bd=1
        )
        self.name_entry.grid(
            row=2, column=0, columnspan=2,
            sticky="ew", pady=(4, 10)
        )

        # clothing dropdowns in two columns
        fields = [
            ("Top", "top_box", 3, 0),
            ("Bottoms", "bottoms_box", 3, 1),
            ("Shoes", "shoes_box", 5, 0),
            ("Outerwear", "outerwear_box", 5, 1),
            ("Accessories", "accessories_box", 7, 0)
        ]

        for label, attribute, row, column in fields:
            tk.Label(
                form,
                text=label,
                bg="#FFFFFF",
                fg="#37312E",
                font=("Arial", 10)
            ).grid(
                row=row, column=column,
                sticky="w", padx=5
            )

            dropdown = ttk.Combobox(
                form,
                values=["None"],
                state="readonly",
                font=("Arial", 10)
            )
            dropdown.set("None")
            dropdown.grid(
                row=row + 1,
                column=column,
                sticky="ew",
                padx=5,
                pady=(4, 10)
            )

            setattr(self, attribute, dropdown)

        form.columnconfigure(0, weight=1)
        form.columnconfigure(1, weight=1)

        # form buttons
        form_buttons = tk.Frame(form, bg="#FFFFFF")
        form_buttons.grid(
            row=9, column=0, columnspan=2,
            pady=(5, 0)
        )

        tk.Button(
            form_buttons,
            text="Save Outfit",
            font=("Arial", 10, "bold"),
            bg="#E7DED4",
            fg="#37312E",
            activebackground="#D5C8BA",
            activeforeground="#37312E",
            relief="flat",
            width=18,
            height=2,
            cursor="hand2",
            command=self.save_outfit
        ).pack(side=tk.LEFT, padx=6)

        tk.Button(
            form_buttons,
            text="Clear Form",
            font=("Arial", 10),
            bg="#E7DED4",
            fg="#37312E",
            relief="flat",
            width=18,
            height=2,
            cursor="hand2",
            command=self.clear_form
        ).pack(side=tk.LEFT, padx=6)

        # Saved outfits heading
        tk.Label(
            self,
            text="Saved Outfits",
            font=("Arial", 16, "bold"),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(pady=(15, 8))

        # table styling
        style = ttk.Style(self)

        style.configure(
            "Outfits.Treeview",
            font=("Arial", 10),
            rowheight=30,
            background="#FFFFFF",
            foreground="#37312E",
            fieldbackground="#FFFFFF"
        )

        style.configure(
            "Outfits.Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#E7DED4",
            foreground="#37312E"
        )

        style.map(
            "Outfits.Treeview",
            background=[("selected", "#D5C8BA")],
            foreground=[("selected", "#37312E")]
        )

        # saved outfits table
        columns = (
            "name", "top", "bottoms",
            "shoes", "outerwear", "accessories"
        )

        # container for the table and scrollbar
        table_frame = tk.Frame(self, bg="#F7F3EE")
        table_frame.pack(
            padx=25,
            pady=(0, 10),
            fill="x"
        )  

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=5,
            selectmode="browse",
            style="Outfits.Treeview"
        )

        # vertical scrollbar
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        headings = {
            "name": "Outfit Name",
            "top": "Top",
            "bottoms": "Bottoms",
            "shoes": "Shoes",
            "outerwear": "Outerwear",
            "accessories": "Accessories"
        }

        for column in columns:
            self.tree.heading(
                column, text=headings[column]
            )
            self.tree.column(
                column, width=125, anchor="center"
            )

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
        )

        # saved outfits action buttons
        actions = tk.Frame(self, bg="#F7F3EE")
        actions.pack(pady=(0, 15))

        button_info = [
            ("View Outfit", self.view_outfit,
             "#E7DED4", "#37312E"),
            ("Edit Outfit", self.edit_outfit,
             "#E7DED4", "#37312E"),
            ("Delete Outfit", self.delete_outfit,
             "#E2B8B4", "#37312E"),
            ("Refresh", self.refresh_outfits,
             "#E7DED4", "#37312E")
        ]

        for text, command, bg, fg in button_info:
            tk.Button(
                actions,
                text=text,
                command=command,
                font=("Arial", 10),
                bg=bg,
                fg=fg,
                relief="flat",
                width=15,
                height=2,
                cursor="hand2"
            ).pack(side=tk.LEFT, padx=8)

        # Load saved data
        self.load_clothing_items()
        self.load_saved_outfits()

    def refresh_outfits(self):
        self.load_clothing_items()
        self.load_saved_outfits()
        self.clear_form()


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
        
        # refresh clothing options from the database
        self.load_clothing_items()

        # check whether selected clothing still exists
        selections = [
            (top, self.top_box),
            (bottoms, self.bottoms_box),
            (shoes, self.shoes_box),
            (outerwear, self.outerwear_box),
            (accessories, self.accessories_box)
        ]

        for name_selected, dropdown in selections:
            if name_selected not in dropdown["values"]:
                messagebox.showerror(
                    "Clothing Unavailable",
                    f"{name_selected} is no longer available. Please select another item.",
                    parent=self
                )
                dropdown.set("None")
                return
        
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

        # check whether an outfit is selected
        if not selected:
            messagebox.showerror(
                "Error",
                "Please select an outfit.",
                parent=self
            )
            return

        # get the selected outfit
        values = self.tree.item(selected[0], "values")

        # create a new window to display the outfit
        view_window = tk.Toplevel(self)
        view_window.title(values[0])
        view_window.geometry("750x720")
        view_window.configure(bg="#F7F3EE")

        # store image references so they remain visible
        view_window.photos = []

        # outfit heading
        tk.Label(
            view_window,
            text=values[0],
            font=("Arial", 22, "bold"),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(pady=(20, 5))

        tk.Label(
            view_window,
            text="Your saved outfit",
            font=("Arial", 10),
            bg="#F7F3EE",
            fg="#70685F"
        ).pack(pady=(0, 15))

        # container for clothing pictures
        gallery = tk.Frame(
            view_window,
            bg="#F7F3EE"
        )
        gallery.pack(padx=20)

        # outfit categories and selected clothing
        clothing = [
            ("Top", values[1]),
            ("Bottoms", values[2]),
            ("Shoes", values[3]),
            ("Outerwear", values[4]),
            ("Accessories", values[5])
        ]

        # check whether the outfit contains any clothing
        has_clothing = False

        for category, name in clothing:
            if name and name != "None":
                has_clothing = True
                break

        # display a message if the outfit is empty
        if not has_clothing:
            tk.Label(
                gallery,
                text="This outfit is empty.\nEdit this outfit to add clothing items.",
                font=("Arial", 12),
                bg="#F7F3EE",
                fg="#70685F",
                justify="center"
            ).pack(pady=50)

        # retrieve clothing information from SQLite
        saved_clothes = self.db.get_clothing_items()

        # position clothing in a grid
        position = 0

        for category, name in clothing:
            if not name or name == "None":
                continue

            row = position // 3
            column = position % 3

            # create a card for each clothing item
            card = tk.Frame(
                gallery,
                bg="#FFFFFF",
                width=210,
                height=220
            )
            card.grid(
                row=row,
                column=column,
                padx=8,
                pady=8
            )
            card.pack_propagate(False)

            tk.Label(
                card,
                text=category,
                font=("Arial", 11, "bold"),
                bg="#FFFFFF",
                fg="#37312E"
            ).pack(pady=(10, 5))

            # locate the clothing record
            image_path = None

            for item in saved_clothes:
                if (item["name"] == name and
                        item["category"] == category):
                    image_path = item.get("image_path")
                    break

            # fixed-size container for the image
            image_frame = tk.Frame(
                card,
                bg="#FFFFFF",
                width=160,
                height=140
            )
            image_frame.pack(pady=5)
            image_frame.pack_propagate(False)

            # image display
            image_label = tk.Label(
                image_frame,
                text="No image available",
                bg="#FFFFFF",
                fg="#70685F",
                font=("Arial", 9),
                anchor="center"
            )
            image_label.pack(
                fill="both",
                expand=True
            )

            # display the PNG if available
            if image_path:
                image_path = image_path.replace("\\", "/")

                full_path = (
                    Path(__file__).resolve().parent
                    / image_path
                )

                if full_path.is_file():
                    try:
                        photo = tk.PhotoImage(
                            file=str(full_path)
                        )

                        # shrink to fit inside the card
                        scale = max(
                            1,
                            (photo.width() + 129) // 130,
                            (photo.height() + 129) // 130
                        )

                        if scale > 1:
                            photo = photo.subsample(
                                scale, scale
                            )

                        image_label.config(
                            image=photo,
                            text=""
                        )

                        # keep the image in memory
                        view_window.photos.append(photo)

                    except tk.TclError:
                        image_label.config(
                            text="Unable to load image"
                        )

            # clothing name
            tk.Label(
                card,
                text=name,
                font=("Arial", 9),
                bg="#FFFFFF",
                fg="#70685F",
                wraplength=190
            ).pack(pady=5)

            position += 1

        # close button
        tk.Button(
            view_window,
            text="Close",
            font=("Arial", 10),
            bg="#E7DED4",
            fg="#37312E",
            relief="flat",
            width=15,
            height=2,
            command=view_window.destroy
        ).pack(pady=15)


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