import tkinter as tk
from clothing_form import ClothingForm
from database import WardrobeDatabase
from wardrobe import WardrobeWindow
from outfits import Outfits


class DigitalWardrobe(tk.Tk):
    def __init__(self):
        super().__init__()

        # main window settings
        self.title("Digital Wardrobe")
        self.geometry("600x450")
        self.resizable(False, False)

        self.db = WardrobeDatabase() # initialize the database connection

        # creating the interface
        self.create_widgets()
        

    def create_widgets(self):
        # Main background
        self.configure(bg="#F7F3EE")

        # Header
        header = tk.Label(
            self,
            text="MY DIGITAL WARDROBE",
            font=("Arial", 12, "bold"),
            bg="#F7F3EE",
            fg="#151413"
        )
        header.pack(pady=(35, 10))

        # Main title
        title_label = tk.Label(
            self,
            text="Your Style, Organized.",
            font=("Arial", 24, "bold"),
            bg="#F7F3EE",
            fg="#151413"
        )
        title_label.pack(pady=10)

        # Description
        description = tk.Label(
            self,
            text="Organize your clothes and create your favourite outfits.",
            font=("Arial", 10),
            bg="#F7F3EE",
            fg="#151413"
        )
        description.pack(pady=(0, 25))

        # My Wardrobe button
        wardrobe_button = tk.Button(
            self,
            text="My Wardrobe",
            font=("Arial", 12, "bold"),
            bg="#37312E",
            fg="#151413",
            width=25,
            height=2,
            relief="flat",
            cursor="hand2",
            command=self.open_wardrobe
        )
        wardrobe_button.pack(pady=8)

        # Add Clothing button
        add_button = tk.Button(
            self,
            text="Add Clothing",
            font=("Arial", 12),
            bg="#E7DED4",
            fg="#151413",
            width=25,
            height=2,
            relief="flat",
            cursor="hand2",
            command=self.open_add_clothing
        )
        add_button.pack(pady=8)

        # My Outfits button
        outfit_button = tk.Button(
            self,
            text="My Outfits",
            font=("Arial", 12),
            bg="#E7DED4",
            fg="#151413",
            width=25,
            height=2,
            relief="flat",
            cursor="hand2",
            command=self.open_outfits
        )
        outfit_button.pack(pady=8)

        # Footer
        footer = tk.Label(
            self,
            text="CCT211 | DIGITAL WARDROBE",
            font=("Arial", 9),
            bg="#F7F3EE",
            fg="#151413"
        )
        footer.pack(pady=15)


    def open_wardrobe(self):
        WardrobeWindow(self, self.db)

    def open_add_clothing(self):
        ClothingForm(self, self.db)

    def open_outfits(self):
        Outfits(self, self.db)

if __name__ == "__main__":
    app = DigitalWardrobe()
    app.mainloop()