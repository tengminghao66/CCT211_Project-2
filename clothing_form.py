import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
import shutil


class ClothingForm(tk.Toplevel):

    def __init__(self, parent, db, on_save=None, item_id=None):
        super().__init__(parent)

        self.db = db
        self.on_save = on_save
        self.item_id = item_id
        self.image_path = None
        self.preview_photo = None
        self.images_folder = Path(__file__).resolve().parent / "images"
        self.images_folder.mkdir(exist_ok=True)

        # window settings
        self.title("Add Clothing")
        self.geometry("480x800")
        self.configure(bg="#F7F3EE")
        self.resizable(False, False)

        # main container
        form_frame = tk.Frame(self, bg="#F7F3EE")
        form_frame.pack(padx=40, pady=20, fill="both", expand=True)

        # heading
        heading = tk.Label(
            form_frame,
            text="Add New Clothing",
            font=("Arial", 22, "bold"),
            bg="#F7F3EE",
            fg="#37312E"
        )
        heading.pack(pady=(10, 5))

        # description
        description = tk.Label(
            form_frame,
            text="Add a new piece to your collection.",
            font=("Arial", 10),
            bg="#F7F3EE",
            fg="#70685F"
        )
        description.pack(pady=(0, 20))

        # clothing name
        tk.Label(
            form_frame,
            text="Clothing Name",
            font=("Arial", 11),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(anchor="w")

        self.name_entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 11),
            bg="white",
            fg="#37312E",
            relief="solid",
            bd=1
        )
        self.name_entry.pack(pady=(5, 15), fill="x")

        # category
        tk.Label(
            form_frame,
            text="Category",
            font=("Arial", 11),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(anchor="w")

        self.category_box = ttk.Combobox(
            form_frame,
            values=["Top", "Bottoms", "Shoes", "Outerwear", "Accessories"],
            state="readonly",
            font=("Arial", 11)
        )
        self.category_box.pack(pady=(5, 15), fill="x")

        # colour
        tk.Label(
            form_frame,
            text="Colour",
            font=("Arial", 11),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(anchor="w")

        self.colour_entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 11),
            bg="white",
            fg="#37312E",
            relief="solid",
            bd=1
        )
        self.colour_entry.pack(pady=(5, 15), fill="x")

        # season
        tk.Label(
            form_frame,
            text="Season",
            font=("Arial", 11),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(anchor="w")

        self.season_box = ttk.Combobox(
            form_frame,
            values=["All","Spring", "Summer", "Autumn", "Winter"],
            state="readonly",
            font=("Arial", 11)
        )
        self.season_box.pack(pady=(5, 20), fill="x")

        # image upload section
        tk.Label(
            form_frame,
            text="Clothing Image (PNG Only)",
            font=("Arial", 11),
            bg="#F7F3EE",
            fg="#37312E"
        ).pack(anchor="w")

        # image preview
        self.image_label = tk.Label(
            form_frame,
            text="No image selected",
            bg="#E7DED4",
            fg="#151413",
            width=25,
            height=7
        )
        self.image_label.pack(pady=(5, 10))

        # upload button
        tk.Button(
            form_frame,
            text="Upload PNG Image",
            font=("Arial", 10),
            bg="#E7DED4",
            fg="#151413",
            relief="flat",
            cursor="hand2",
            command=self.upload_image
        ).pack(pady=(0, 15))

        # save button
        save_button = tk.Button(
            form_frame,
            text="Save Clothing",
            font=("Arial", 12, "bold"),
            bg="#37312E",
            fg="#151413",
            activebackground="#5C534D",
            activeforeground="#151413",
            relief="flat",
            height=2,
            cursor="hand2",
            command=self.save_clothing
        )
        save_button.pack(fill="x", pady=(5, 10))

        # fill form when editing an existing item
        if self.item_id is not None:
            self.title("Edit Clothing")
            heading.config(text="Edit Clothing")
            description.config(text="Update your clothing details.")
            save_button.config(text="Save Changes")

            for clothing in self.db.get_clothing_items():
                if clothing["id"] == self.item_id:
                    self.name_entry.insert(0, clothing["name"])
                    self.category_box.set(clothing["category"])
                    self.colour_entry.insert(0, clothing["colour"])
                    self.season_box.set(clothing["season"])

                    # display the existing clothing image
                    saved_path = clothing.get("image_path")

                    if saved_path:
                        saved_path = saved_path.replace("\\", "/")

                        full_path = (
                            Path(__file__).resolve().parent
                            / saved_path
                        )

                        if full_path.is_file():
                            self.show_existing_image(full_path)

                    break

    def show_existing_image(self, file_path):
        try:
            photo = tk.PhotoImage(file=str(file_path))

            scale = max(
                1,
                (photo.width() + 149) // 150,
                (photo.height() + 149) // 150
            )

            if scale > 1:
                photo = photo.subsample(scale, scale)

            self.preview_photo = photo
            self.image_label.config(
                image=self.preview_photo,
                text="",
                width=150,
                height=150
            )

        except tk.TclError:
            self.image_label.config(
                image="",
                text="Image unavailable"
            )

    def upload_image(self):
        # let the user select a PNG image
        file_path = filedialog.askopenfilename(
            title="Select Clothing Image",
            filetypes=[("PNG Images", "*.png")],
            parent=self
        )

        # stop if the user cancels
        if not file_path:
            return

        # check the file extension
        if Path(file_path).suffix.lower() != ".png":
            messagebox.showerror(
                "Invalid Image",
                "Please select a PNG image.",
                parent=self
            )
            return

        try:
            # load the image using Tkinter
            photo = tk.PhotoImage(file=file_path)

            # Shrink large images for the preview
            scale = max(
                1,
                (photo.width() + 149) // 150,
                (photo.height() + 149) // 150
            )

            if scale > 1:
                photo = photo.subsample(scale, scale)

        except tk.TclError:
            messagebox.showerror(
                "Invalid Image",
                "The selected file is not a valid PNG image.",
                parent=self
            )
            return

        # remember the selected image
        self.image_path = file_path
        self.preview_photo = photo

        # show the image preview
        self.image_label.config(
            image=self.preview_photo,
            text="",
            width=150,
            height=150
        )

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
        
        # prevent duplicate clothing names
        for item in self.db.get_clothing_items():
            if item["id"] != self.item_id:
                if (item["name"].lower() == name.lower() and
                    item["category"] == category):
                    messagebox.showerror(
                        "Duplicate Clothing",
                        "A clothing item with the same name already exists in this category.",
                        parent=self
                    )
                    return
                
        #prevent None from being used as a clothing name
        if name.lower() == "none":
            messagebox.showerror(
                "Invalid Clothing Name",
                "Please choose a different clothing name.",
                parent=self
            )
            return
        
        # add new clothing or update existing clothing
        if self.item_id is None:
            self.item_id = self.db.add_item(
                name, category, colour, season
            )
            message = "Clothing item added successfully!"
        else:
            self.db.update_item(
                self.item_id, name, category, colour, season
            )
            message = "Clothing item updated successfully!"

        #save the image if one was selected
        if self.image_path is not None:
            source = Path(self.image_path)
            destination = (
                self.images_folder / f"item_{self.item_id}.png"
            )

            try:
                if source.resolve() != destination.resolve():
                    shutil.copy2(source, destination)

                #store a relative image path in SQLite
                relative_path = (
                    Path("images") / destination.name
                )

                self.db.set_clothing_image(
                    self.item_id,
                    relative_path.as_posix()
                )

            except OSError as error:
                messagebox.showwarning(
                    "Image Error",
                    f"Clothing was saved, but the image could not "
                    f"be saved:\n{error}",
                    parent=self
                )


        messagebox.showinfo(
            "Success",
            message,
            parent=self
        )

        # refresh wardrobe table
        if self.on_save:
            self.on_save()

        self.destroy()


