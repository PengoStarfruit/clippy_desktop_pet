import tkinter as tk, threading, turtle, ctypes
from typing import Type
from tkinter import *
from pathlib import Path
from enum import Enum

class Main():
    def __init__(self) -> None:
        self.root : Type[tk.TK] = tk.Tk()
        
        self.currentState : str = "airplane"
        self.currentFrame : int = 0
        
        self.framesDir : str = ".//frames//"
        
        
        #XP colors
        bg_color = "#edead9"
        title_color = "#2060dd"
        border_color = "#2060dd"
        
        #Animation Frames
        self.airplane : list = self.loadFrames("airplane")
        
        #Root window attributes
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.geometry("150x180")
        
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        #XP Elements
        self.border = tk.Frame(self.root, bg=border_color, bd=2)
        self.border.pack(fill="both", expand=True)
        self.border.grid(row=0, column=0, sticky="nsew")
        self.border.grid_rowconfigure(0, weight=1)
        self.border.grid_columnconfigure(0, weight=1)
        
        self.window = tk.Frame(self.border, bg=bg_color)
        self.window.pack(fill="both", expand=True, padx=2, pady=2)
        self.window.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        self.window.grid_rowconfigure(1, weight=1)
        self.window.grid_columnconfigure(0, weight=1)

        self.titleBar = tk.Frame(self.window, bg=title_color, height=28)
        self.titleBar.grid(row=0, column=0, sticky="ew")
        self.titleBar.grid_columnconfigure(0, weight=1)
        
        self.title = tk.Label(self.titleBar, text="Clippy", bg=title_color, fg="white",font=("Tahoma", 9, "bold"))
        self.title.grid(row=0, column=0, sticky="w", padx=8)
        
        self.closeButton = tk.Button(self.titleBar, text="X", command=self.root.destroy, bg="#D9544F", fg="white", bd=1, relief="raised", font=("Tahoma", 8, "bold"), width=3)
        self.closeButton.grid(row=0, column=1, padx=3, pady=2, sticky="e")
        
        #clippy :3
        self.clippy : Type[tk.Label] = tk.Label(self.window, image=self.airplane[0], bg=bg_color)
        self.clippy.grid(row=1, column=0, sticky="nsew")
        
        #Draging functionality
        self.titleBar.bind("<Button-1>", self.startMove)
        self.titleBar.bind("<B1-Motion>", self.moveWindow)
        
        self.root.after(100, self.playAnimation)
        self.root.mainloop()
        
    def loadFrames(self,ani : str) -> list:
        """_summary_
        ani - animation folder name
        
        Appends frames of animation given.
        """
        path : Path = Path(self.framesDir + ani)
        
        frames : list = []

        for file in sorted(path.glob("*.png")):
            frames.append(tk.PhotoImage(file=file))

        return frames
    
    def playAnimation(self):
        match self.currentState:
            case "airplane":
                if self.currentFrame >= len(self.airplane):
                    self.currentFrame = 0    
                self.clippy.configure(image=self.airplane[self.currentFrame])
        self.currentFrame += 1
        self.root.after(100, self.playAnimation)
    
    def update(self) -> None:
        """_summary_
        Is called recursively.
        """
        pass
        
    def startMove(self, event):
        self.root.x = event.x
        self.root.y = event.y

    def moveWindow(self, event):
        x = event.x_root - self.root.x
        y = event.y_root - self.root.y
        self.root.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    Main()