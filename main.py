import tkinter as tk, threading
from typing import Type

class Main():
    def __init__(self) -> None:
        root : Type[tk.TK] = tk.Tk()
        #root.wait_visibility(root)
        root.wm_attributes('-alpha', 0.7)
        root.mainloop()
        





if __name__ == "__main__":
    Main()