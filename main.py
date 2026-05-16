import tkinter as tk, threading, random, time
from typing import Type
from playsound3 import playsound
from tkinter import *
from pathlib import Path

class StateMachine():
    def __init__(self):
        self.states : dict = {} # figure this gargon out
        
        self.soundsDir : str = ".//sounds//"
        
        self.queue : list = ["bike"]
        
        self.currentState : str = self.queue[0]
        self.nextState : str = "idle"
        
        self.currentFrame = 0
        
        startThread = threading.Thread(target=playsound,
                                       args=(f"{self.soundsDir}start.mp3",),
                                       daemon=True)
        startThread.start()

        updateThread = threading.Thread(target=self.update)
        updateThread.start()
        
    # add state queue
    
    def update(self) -> None:
        print("test")
        time.sleep(3)
        self.update()
    
    def getCurrentState(self):
        return self.currentState
    
    def incrementFrame(self, maxFrames) -> None:
        if self.currentFrame >= maxFrames - 1:
            self.currentFrame = 0
        else:
            self.currentFrame += 1
    
    def getCurrentFrame(self) -> int:
        return self.currentFrame
    
    def openApp():
        pass
    
    def newWindow():
        pass
    
class Main():
    def __init__(self) -> None:
        self.root : Type[tk.TK] = tk.Tk()
        
        self.stateMachine : type[StateMachine] = StateMachine()
        
        self.state : str = self.stateMachine.getCurrentState()
        
        self.framesDir : str = ".//frames//"
        
        #XP colors
        bgColor : str = "#edead9"
        titleColor : str = "#2060dd"
        borderColor : str = "#2060dd"
        
        #Animation Frames
        self.airplane : list = self.loadFrames("airplane")
        self.idle : list = self.loadFrames("idle")
        self.bike : list = self.loadFrames("bike")
        
        #Root window attributes
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.geometry("150x180")
        
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        #XP Elements
        self.border = tk.Frame(self.root, bg=borderColor, bd=2)
        self.border.pack(fill="both", expand=True)
        self.border.grid(row=0, column=0, sticky="nsew")
        self.border.grid_rowconfigure(0, weight=1)
        self.border.grid_columnconfigure(0, weight=1)  
        
        self.window = tk.Frame(self.border, bg=bgColor)
        self.window.pack(fill="both", expand=True, padx=2, pady=2)
        self.window.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        self.window.grid_rowconfigure(1, weight=1)
        self.window.grid_columnconfigure(0, weight=1)

        self.titleBar = tk.Frame(self.window, bg=titleColor, height=28)
        self.titleBar.grid(row=0, column=0, sticky="ew")
        self.titleBar.grid_columnconfigure(0, weight=1)
        
        self.title = tk.Label(self.titleBar, text="MsXP - Clippy", bg=titleColor, fg="white",font=("Tahoma", 9, "bold"))
        self.title.grid(row=0, column=0, sticky="w", padx=8)
        
        self.closeButton = tk.Button(self.titleBar, text="X", command=self.root.destroy, bg="#D9544F", fg="white", bd=1, relief="raised", font=("Tahoma", 8, "bold"), width=3)
        self.closeButton.grid(row=0, column=1, padx=3, pady=2, sticky="e")
        
        #clippy :3
        self.clippy : Type[tk.Label] = tk.Label(self.window, image=self.airplane[0], bg=bgColor)
        self.clippy.grid(row=1, column=0, sticky="nsew")
        
        #Dragging functionality
        self.titleBar.bind("<Button-1>", self.startMove)
        self.titleBar.bind("<B1-Motion>", self.moveWindow)
        
        
        
        self.root.after(100, self.playAnimation)
        self.root.mainloop()
        
    def loadFrames(self,ani : str) -> list:
        path : Path = Path(self.framesDir + ani)
        
        frames : list = []

        for file in sorted(path.glob("*.png")):
            frames.append(tk.PhotoImage(file=file))

        return frames
    
    def playAnimation(self):
        match self.state:
            case "idle":  
                self.clippy.configure(image=self.idle[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.idle))
            case "airplane":   
                self.clippy.configure(image=self.airplane[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.airplane))
            case "bike":
                self.clippy.configure(image=self.bike[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.bike))
        
        self.root.after(100, self.playAnimation)      
        
    def startMove(self, event) -> None:
        self.root.x = event.x
        self.root.y = event.y

    def moveWindow(self, event) -> None:
        x = event.x_root - self.root.x
        y = event.y_root - self.root.y
        self.root.geometry(f"+{x}+{y}")
      

if __name__ == "__main__":
    Main()