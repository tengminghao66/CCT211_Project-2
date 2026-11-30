import tkinter as tk
from tkinter import messagebox

class WardrobeWindow(tk.Toplevel):
    def __init__(self, parent, db):
        super().__init__(parent)
        self.db = db