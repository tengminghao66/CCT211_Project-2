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
        # title 
        title_label = tk.Label(
            self,
            text="Digital Wardrobe",
            font=("Arial", 22, "bold")
        )
        title_label.pack(pady=30)

        # wardrobe button
        wardrobe_button = tk.Button(
            self,
            text="My Wardrobe",
            width=25,
            height=2,
            command=self.open_wardrobe
        )
        wardrobe_button.pack(pady=10)

        # add clothing button
        add_button = tk.Button(
            self,
            text="Add Clothing",
            width=25,
            height=2,
            command=self.open_add_clothing
        )
        add_button.pack(pady=10)

        # add outfit button
        outfit_button = tk.Button(
            self,
            text="My Outfits",
            width=25,
            height=2,
            command=self.open_outfits
        )
        outfit_button.pack(pady=10)

    def open_wardrobe(self):
        WardrobeWindow(self, self.db)

    def open_add_clothing(self):
        ClothingForm(self, self.db)

    def open_outfits(self):
        Outfits(self, self.db)

if __name__ == "__main__":
    app = DigitalWardrobe()
    app.mainloop()