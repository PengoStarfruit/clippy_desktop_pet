import tkinter as tk, threading, turtle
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
        
        self.airplane : list = self.loadFrames("airplane")
        
        #Root window attributes
        self.root.attributes('-topmost', True, '-toolwindow', True)
        self.root.geometry("90x120")
        
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        
        #clippy :3
        self.clippy : Type[tk.Button] = tk.Button(self.root, image=self.airplane[0])
        self.clippy.grid(row=0, column=0, sticky="nsew")
        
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
        

if __name__ == "__main__":
    Main()