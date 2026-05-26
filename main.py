import tkinter as tk, threading, time
from playsound3 import playsound
from tkinter import *
from pathlib import Path

class State():
    def __init__(self, nextState : str = "", repeat : int = 0, sfx : str = "") -> None:
        self.soundsDir : str = ".//sounds//"
        self.nextState : str = nextState
        self.repeat : int = repeat
        self.sfx = sfx
    
    def playSound(self):
        soundThread = threading.Thread(target=playsound,
                                       args=(f"{self.soundsDir}{self.sfx}.mp3",),
                                       daemon=True)
        soundThread.start()
    
class StateMachine():
    def __init__(self):
        self.states : dict = {
            "bike_entrance" : State("idle2",sfx="start"),
            "bike_exit" : State(nextState="bike_entrance"),
            "idle2" : State(nextState="bike_exit")#repeat= -1) 
            }
        
        self.StateQueue : list = []
        
        
        self.currentState : str = "bike_entrance"
        self.animationFinished : bool = False
        self.repeat : int = 0
        
        self.currentFrame = 0
        
        # add task where you have to feed him txt files on your pc
    # add state queue
    
    def incrementFrame(self, maxFrames) -> None:
        if self.currentFrame >= maxFrames - 1:
            self.animationFinished = True
            self.currentFrame = 0
        else:
            self.currentFrame += 1
    
    def changeState(self) -> None:
        self.currentState = self.StateQueue[0]
        if self.states[self.currentState].nextState != "":
            self.StateQueue.append(self.states[self.currentState].nextState)
        if self.states[self.currentState].sfx != "":
            self.states[self.currentState].playSound()
        self.StateQueue.pop(0)
        
class Main():
    def __init__(self) -> None:
        self.root = tk.Tk()
        
        self.stateMachine = StateMachine()
        
        self.framesDir : str = ".//frames//"
        
        #XP colors
        bgColor : str = "#edead9"
        titleColor : str = "#2060dd"
        borderColor : str = "#2060dd"
        
        #Animation Frames
        self.animationFrames : dict = {
        "airplane" : self.loadFrames("airplane"),
        "idle1" : self.loadFrames("idle1"),
        "bike_entrance" : self.loadFrames("bike_entrance"),
        "bike_exit" : self.loadFrames("bike_exit"),
        "idle2" : self.loadFrames("idle2")
        }
        
        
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
        self.clippy = tk.Label(self.window, bg=bgColor)
        self.clippy.grid(row=1, column=0, sticky="nsew")
        
        #Dragging functionality
        self.titleBar.bind("<Button-1>", self.startMove)
        self.titleBar.bind("<B1-Motion>", self.moveWindow)
        self.title.bind("<Button-1>", self.startMove)
        self.title.bind("<B1-Motion>", self.moveWindow)
        
        self.stateMachine.states["bike_entrance"].playSound()
        
        self.root.after(10, self.playAnimation)
        self.root.mainloop()
        
    def loadFrames(self,ani : str) -> list:
        #loads all frames in their respective directories
        path = Path(self.framesDir + ani)
        
        frames : list = []

        for file in sorted(path.glob("*.png")):
            frames.append(tk.PhotoImage(file=file))

        return frames
    
    def playAnimation(self):
        #switches animation based on current state
        currentState : str = self.stateMachine.currentState
        states : dict = self.stateMachine.states
        
        if len(self.stateMachine.StateQueue) == 0 and states[currentState].nextState != "":
            self.stateMachine.StateQueue.append(states[currentState].nextState)
            
        if len(self.stateMachine.StateQueue) != 0 and self.stateMachine.animationFinished and self.stateMachine.repeat <= 0:
            self.stateMachine.animationFinished = False
            self.stateMachine.changeState()
        
        self.clippy.configure(image=self.animationFrames[self.stateMachine.currentState][self.stateMachine.currentFrame])
        self.stateMachine.incrementFrame(len(self.animationFrames[self.stateMachine.currentState]))
        
        self.root.after(120, self.playAnimation)
    
    #draggability functionality    
    def startMove(self, event) -> None:
        self.root.x = event.x
        self.root.y = event.y

    def moveWindow(self, event) -> None:
        x = event.x_root - self.root.x
        y = event.y_root - self.root.y
        self.root.geometry(f"+{x}+{y}")

if __name__ == "__main__":
    Main()