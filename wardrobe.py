import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from clothing_form import ClothingForm


category = ["All", "Top", "Bottoms", "Shoes", "Outerwear", "Accessories"]
season = ["All", "Spring", "Summer", "Autumn", "Winter"]

#create wardrobe window and table
class WardrobeWindow(tk.Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db
        self.geometry("950x550")
        self.minsize(750,500)
        self.title("My Wardrobe")
        self.create_widgets()
        self.refresh_tree()

    def create_widgets(self):
        # background
        self.configure(bg="#F7F3EE")

        # heading
        tk.Label(
            self,
            text="My Wardrobe",
            font=("Arial", 22, "bold"),
            bg="#F7F3EE",
            fg="#151413"
        ).pack(pady=(20, 5))

        tk.Label(
            self,
            text="Browse and manage your clothing collection.",
            font=("Arial", 10),
            bg="#F7F3EE",
            fg="#151413"
        ).pack(pady=(0, 12))

        # filter section
        filter_frame = tk.Frame(self, bg="#F7F3EE")
        filter_frame.pack(pady=8, padx=20)

        tk.Label(
            filter_frame,
            text="Category:",
            bg="#F7F3EE",
            fg="#151413",
            font=("Arial", 10)
        ).pack(side=tk.LEFT, padx=5)

        self.category_filter = ttk.Combobox(
            filter_frame,
            values=category,
            state="readonly",
            width=14
        )
        self.category_filter.set("All")
        self.category_filter.pack(side=tk.LEFT, padx=5)
        self.category_filter.bind(
            "<<ComboboxSelected>>",
            lambda event: self.refresh_tree()
        )

        tk.Label(
            filter_frame,
            text="Season:",
            bg="#F7F3EE",
            fg="#151413",
            font=("Arial", 10)
        ).pack(side=tk.LEFT, padx=5)

        self.season_filter = ttk.Combobox(
            filter_frame,
            values=season,
            state="readonly",
            width=14
        )
        self.season_filter.set("All")
        self.season_filter.pack(side=tk.LEFT, padx=5)
        self.season_filter.bind(
            "<<ComboboxSelected>>",
            lambda event: self.refresh_tree()
        )

        tk.Label(
            filter_frame,
            text="Colour:",
            bg="#F7F3EE",
            fg="#151413",
            font=("Arial", 10)
        ).pack(side=tk.LEFT, padx=5)

        self.colour_filter = tk.Entry(
            filter_frame,
            width=14,
            font=("Arial", 10),
            bg="white",
            fg="#151413",
            relief="solid",
            bd=1
        )
        self.colour_filter.pack(side=tk.LEFT, padx=5)
        self.colour_filter.bind(
            "<KeyRelease>",
            lambda event: self.refresh_tree()
        )

        # table style
        style = ttk.Style(self)
        style.configure(
            "Wardrobe.Treeview",
            font=("Arial", 10),
            rowheight=32,
            background="#FFFFFF",
            foreground="#37312E",
            fieldbackground="#FFFFFF"
        )
        style.configure(
            "Wardrobe.Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#E7DED4",
            foreground="#151413"
        )
        style.map(
            "Wardrobe.Treeview",
            background=[("selected", "#D5C8BA")],
            foreground=[("selected", "#151413")]
        )
        # container for the clothing table and image preview
        content_frame = tk.Frame(self, bg="#F7F3EE")
        content_frame.pack(
            padx=20,
            pady=(10, 15),
            fill=tk.X
        )

        #clothing table container
        table_frame = tk.Frame(content_frame, bg="#F7F3EE")
        table_frame.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=(0, 15)
        )
        # clothing table
        columns = ["name", "category", "colour", "season"]

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            style="Wardrobe.Treeview",
            height=8,
            selectmode="browse"
        )

        #vertical scrollbar
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        for col in columns:
            self.tree.heading(col, text=col.capitalize())
            self.tree.column(col, width=110, minwidth=75, anchor="center")

        self.tree.tag_configure("even", background="#FFFFFF")
        self.tree.tag_configure("odd", background="#F1EBE4")

        self.tree.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
        )

        # Image preview section
        image_frame = tk.Frame(
            content_frame,
            bg="#FFFFFF",
            width=180,
            height=300
        )
        image_frame.pack(side=tk.RIGHT, fill=tk.Y)
        image_frame.pack_propagate(False)

        tk.Label(
            image_frame,
            text="Clothing Image",
            font=("Arial", 11, "bold"),
            bg="#FFFFFF",
            fg="#151413"
        ).pack(pady=(12, 10))

        self.image_label = tk.Label(
            image_frame,
            text="Select a clothing item",
            font=("Arial", 9),
            bg="#FFFFFF",
            fg="#151413",
            wraplength=160
        )
        self.image_label.pack(expand=True)

        # keep a reference to the displayed image
        self.preview_photo = None

        # update preview whenever a table row is selected
        self.tree.bind(
            "<<TreeviewSelect>>",
            self.show_clothing_image
        )

        # action buttons
        button_frame = tk.Frame(self, bg="#F7F3EE")
        button_frame.pack(pady=(5, 20))

        tk.Button(
            button_frame,
            text="Add Clothing",
            font=("Arial", 10, "bold"),
            bg="#37312E",
            fg="#151413",
            activebackground="#5C534D",
            activeforeground="#151413",
            relief="flat",
            width=15,
            height=2,
            cursor="hand2",
            command=self.add_item
        ).pack(side=tk.LEFT, padx=8)

        tk.Button(
            button_frame,
            text="Edit Clothing",
            font=("Arial", 10),
            bg="#E7DED4",
            fg="#151413",
            relief="flat",
            width=15,
            height=2,
            cursor="hand2",
            command=self.edit_item
        ).pack(side=tk.LEFT, padx=8)

        tk.Button(
            button_frame,
            text="Delete Clothing",
            font=("Arial", 10),
            bg="#9B5550",
            fg="#151413",
            activebackground="#85423D",
            activeforeground="#151413",
            relief="flat",
            width=15,
            height=2,
            cursor="hand2",
            command=self.delete_item
        ).pack(side=tk.LEFT, padx=8)


    def refresh_tree(self):
        self.tree.delete(*self.tree.get_children())

        items = self.db.get_clothing_items(
            category=self.category_filter.get(),
            colour=self.colour_filter.get(),
            season=self.season_filter.get()
        )

        for index, item in enumerate(items):
            # alternate row colours
            row_tag = "even" if index % 2 == 0 else "odd"

            self.tree.insert(
                "",
                "end",
                iid=str(item["id"]),
                values=(
                    item["name"],
                    item["category"],
                    item["colour"],
                    item["season"]
                ),
                tags=(row_tag,)
            )
        # clear the preview after refreshing the table
        self.show_clothing_image()


    def show_clothing_image(self, event=None):
        selected = self.tree.selection()

        # Clear the image when nothing is selected
        if not selected:
            self.preview_photo = None
            self.image_label.config(
                image="",
                text="Select a clothing item"
            )
            return

        item_id = int(selected[0])

        # find the selected clothing item
        clothing_item = None

        for item in self.db.get_clothing_items():
            if item["id"] == item_id:
                clothing_item = item
                break

        if clothing_item is None:
            return

        image_path = clothing_item.get("image_path")

        # clothing without an image
        if not image_path:
            self.preview_photo = None
            self.image_label.config(
                image="",
                text="No image available"
            )
            return

        # make the image path compatible with Windos and macOS
        image_path = image_path.replace("\\", "/")
        
        # locate the image within the project folder
        full_path = (
            Path(__file__).resolve().parent / image_path
        )

        if not full_path.is_file():
            self.preview_photo = None
            self.image_label.config(
                image="",
                text="Image file not found"
            )
            return

        try:
            photo = tk.PhotoImage(file=str(full_path))

            # Resize image to fit the preview
            scale = max(
                1,
                (photo.width() + 159) // 160,
                (photo.height() + 199) // 200
            )

            if scale > 1:
                photo = photo.subsample(scale, scale)

            self.preview_photo = photo

            self.image_label.config(
                image=self.preview_photo,
                text=""
            )

        except tk.TclError:
            self.preview_photo = None
            self.image_label.config(
                image="",
                text="Unable to display image"
            )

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
