import tkinter as tk, threading
from typing import Type

class Main():
    def __init__(self) -> None:
        root : Type[tk.TK] = tk.Tk()
        
        root.attributes('-topmost', True)
        root.overrideredirect(True)
        root.geometry("150x150")
        root.wm_attributes('-alpha', 0.8)
        root.mainloop()
        





if __name__ == "__main__":
    Main()