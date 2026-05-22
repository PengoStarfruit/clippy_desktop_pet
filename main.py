import tkinter as tk, threading, random, time
from typing import Type
from playsound3 import playsound
from tkinter import *
from pathlib import Path

class State():
    def __init__(self, name : str, nextState : str = "", repeat : int = 0, sfx : str = "") -> None:
        self.name = name
        self.soundsDir : str = ".//sounds//"
        self.nextState : type[State] = nextState
        self.repeat : int = repeat
        self.sfx = sfx
    
    def getName(self) -> str:
        return self.name
        
    def getNextState(self):
        return self.nextState
    
    def getRepeats(self) -> int:
        return self.repeat
    
    def playSound(self):
        soundThread = threading.Thread(target=playsound,
                                       args=(f"{self.soundsDir}{self.sfx}.mp3","start"),
                                       daemon=True)
        soundThread.start()
    
class StateMachine():
    def __init__(self):
        self.states : dict = {"bike_entrance" : State("bike_entrance", "bike_exit", 0, "start"),
                              "bike_exit" : State("bike_exit", "", 0, "")} # figure this jargon out
        
        self.seed : int = random.randint(1,100)
        self.animationQueue : list = ["idle1", "bike_exit"]
        
        self.stateQueue : list = []
        self.currentState = None
        
        self.currentAnimation : str = "bike_entrance"
        self.animationFinished : bool = False
        self.repeat : int = 0
        
        self.currentFrame = 0

        updateThread = threading.Thread(target=self.update, daemon=True)
        updateThread.start()
        
        # add task where you have to feed him txt files on your pc
    # add state queue
    
    def update(self) -> None:
        while True:
            if len(self.animationQueue) != 0 and self.animationFinished and self.repeat == 0:
                self.animationFinished = False
                self.changeState()
            time.sleep(0.1)
    
    def getCurrentAnimation(self) -> str:
        return self.currentAnimation
    
    def incrementFrame(self, maxFrames) -> None:
        if self.currentFrame >= maxFrames - 1:
            self.animationFinished = True
            self.currentFrame = 0
        else:
            self.currentFrame += 1
    
    def getCurrentFrame(self) -> int:
        return self.currentFrame
    
    def openApp(self):
        pass
    
    def newWindow(self):
        pass
    
    def changeState(self) -> None:
        self.currentAnimation = self.animationQueue[0]
        self.animationQueue.pop(0)
        self.seed = random.randint(1,100)
        
    def close(self) -> None:
        pass
    
class Main():
    def __init__(self) -> None:
        self.root : Type[tk.TK] = tk.Tk()
        
        self.stateMachine : type[StateMachine] = StateMachine()
        
        self.framesDir : str = ".//frames//"
        
        #XP colors
        bgColor : str = "#edead9"
        titleColor : str = "#2060dd"
        borderColor : str = "#2060dd"
        
        #Animation Frames
        self.airplane : list = self.loadFrames("airplane")
        self.idle1 : list = self.loadFrames("idle1")
        self.bikeEntrance : list = self.loadFrames("bike_entrance")
        self.bikeExit : list = self.loadFrames("bike_exit")
        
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
        self.title.bind("<Button-1>", self.startMove)
        self.title.bind("<B1-Motion>", self.moveWindow)
        

        self.root.after(10, self.playAnimation)
        self.root.mainloop()
        
    def loadFrames(self,ani : str) -> list:
        #loads all frames in their respective directories
        path : Path = Path(self.framesDir + ani)
        
        frames : list = []

        for file in sorted(path.glob("*.png")):
            frames.append(tk.PhotoImage(file=file))

        return frames
    
    def playAnimation(self):
        #switches animation based on current state
        match self.stateMachine.getCurrentAnimation():
            case "idle1":  
                self.clippy.configure(image=self.idle1[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.idle1))
            case "airplane":   
                self.clippy.configure(image=self.airplane[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.airplane))
            case "bike_entrance":
                self.clippy.configure(image=self.bikeEntrance[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.bikeEntrance))
            case "bike_exit":
                self.clippy.configure(image=self.bikeExit[self.stateMachine.getCurrentFrame()])
                self.stateMachine.incrementFrame(len(self.bikeExit))
        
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