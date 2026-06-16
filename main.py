import tkinter as tk, threading, random, subprocess, getpass, os
from playsound3 import playsound
from tkinter import *
from pathlib import Path

class popupWindow():
    def __init__(self, title : str, msg : str, sfx : str):
        self.root = Toplevel()
        
        self.soundsDir : str = ".\\sounds\\"
        self.sfx = sfx
        
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        
        self.root.geometry(f"+{self.screen_width//random.randint(2,4)}+{self.screen_height//random.randint(2,4)}")
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        
        #XP colors
        bgColor : str = "#edead9"
        titleColor : str = "#2060dd"
        borderColor : str = "#2060dd"
        closeColor : str = "#D9544F"

        
        self.border = tk.Frame(self.root, bg=borderColor, bd=2)
        self.border.grid(row=0, column=0, sticky="nsew")
        self.border.grid_rowconfigure(0, weight=1)
        self.border.grid_columnconfigure(0, weight=1)  
        
        self.window = tk.Frame(self.border, bg=bgColor)
        self.window.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        self.window.grid_rowconfigure(1, weight=1)
        self.window.grid_columnconfigure(0, weight=1)

        self.titleBar = tk.Frame(self.window, bg=titleColor, height=28)
        self.titleBar.grid(row=0, column=0, sticky="ew")
        self.titleBar.grid_columnconfigure(0, weight=1)
        
        self.title = tk.Label(self.titleBar, text=title, bg=titleColor, fg="white",font=("Tahoma", 9, "bold"))
        self.title.grid(row=0, column=0, sticky="w", padx=8)
        
        self.closeImage = tk.PhotoImage(file=".//icons//Exit.png")
        self.closeButton = tk.Button(self.titleBar, image=self.closeImage, command=self.root.destroy, bg=closeColor, fg="white", bd=0, relief="solid", font=("Tahoma", 8, "bold"), width= 22, height= 22)
        self.closeButton.grid(row=0, column=1, padx=3, pady=2, sticky="e")
        
        self.okButton = tk.Button(self.window, text= "Ok", font=("Tahoma", 8), width= 6,bg= bgColor,fg= "#928d8b", relief="raised", bd= 2, command=self.root.destroy)
        self.okButton.grid(row= 2, column= 0, sticky="s",pady=8)
        
        self.msg = tk.Label(self.window, text=msg, bg=bgColor, fg="black", font=("Trebuchet", 9), anchor="w", justify="left")
        self.msg.grid(row=1, column=0, sticky="w", padx=8)
        
        self.titleBar.bind("<Button-1>", self.startMove)
        self.titleBar.bind("<B1-Motion>", self.moveWindow)
        self.title.bind("<Button-1>", self.startMove)
        self.title.bind("<B1-Motion>", self.moveWindow)
        
        self.playSound()
            
    def startMove(self, event) -> None:
        self.root.x = event.x
        self.root.y = event.y

    def moveWindow(self, event) -> None:
        x = event.x_root - self.root.x
        y = event.y_root - self.root.y
        self.root.geometry(f"+{x}+{y}")    

    def playSound(self):
        soundThread = threading.Thread(target=playsound,
                                       args=(f"{self.soundsDir}{self.sfx}.mp3",),
                                       daemon=True)
        soundThread.start()
    
class State():
    def __init__(self, nextState : str = "", repeat : int = random.randint(3,10), sfx : str = "", speed : int = 120) -> None:
        self.soundsDir : str = ".\\sounds\\"
        self.nextState : str = nextState
        self.repeat : int = repeat
        self.speed : int = speed
        self.sfx = sfx
    
    def playSound(self):
        soundThread = threading.Thread(target=playsound,
                                       args=(f"{self.soundsDir}{self.sfx}.mp3",),
                                       daemon=True)
        soundThread.start()
    
        
class Main():
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.time = 0
        
        self.hunger : int = 6
        
        self.states : dict = {
            "bike_entrance" : State("idle2",repeat=0, sfx="entrance"),
            "bike_exit" : State(repeat=0,sfx="exit_bike"),
            "idle2" : State(), 
            "music" : State(repeat=0, nextState= "music_playing",sfx="music_playing"),
            "music_playing" : State(repeat=0, nextState="music_ending"),
            "music_ending" : State(repeat=0, nextState="idle2"),
            "airplane" : State(repeat=0, sfx="airplane"),
            "eepy" : State(repeat = 0, nextState="idle2"),
            "check" : State(repeat=0, nextState="check_reverse", speed=80,sfx="check"),
            "check_reverse" : State(repeat=0, nextState="idle2", speed=80),
            "shrink" : State(repeat = 0, nextState="idle2"),
            "notes" : State(repeat = 0, nextState="idle2",sfx="notes"),
            "airplane" : State(repeat = 0, sfx="airplane"),
            "alert" : State(repeat=0, nextState="idle2", speed= 80),
            "atom" : State(repeat=0,nextState="idle2",sfx="atom"),
            "eye_glass" : State(repeat=0,nextState="idle2",sfx="spy_glass"),
            "stroke" : State(repeat=0,nextState="idle2",sfx="dial_up"),
            "eepy2" : State(repeat=0,nextState="eepy2_reverse"),
            "eepy2_reverse" : State(repeat=0,nextState="idle2"),
            "tornado" : State(repeat = 0,sfx="tornado"),
            "rest" : State(repeat = 0, nextState="rest_reverse"),
            "rest_reverse" : State(repeat=0,nextState="idle2"),
            "search" : State(repeat = 0, nextState="idle2"),
            "glasses" : State(repeat = 0, nextState="idle2",sfx="glasses"),
            "print" : State(repeat = 0, nextState="print_reverse",sfx="printing"),
            "print_reverse" : State(repeat = 0, nextState="idle2"),
            "rigor_mortis" : State(repeat = -1,sfx="creepy_bell"),
            "think" : State(repeat = 0, nextState="idle2"),
            "look" : State(repeat = 0, nextState="idle2",sfx="knocking"),
            "point_down" : State(repeat = 0, nextState="idle2"),
            "point_up" : State(repeat = 0, nextState="idle2"),
            "point_swing" : State(repeat = 0, nextState="idle2")
            }
        
        self.StateQueue : list = []
        
        self.currentState : str = "bike_entrance"
        self.animationFinished : bool = False
        self.repeat : int = 0
        
        self.currentFrame = 0
        
        self.soundsDir : str = ".\\sounds\\"
        self.framesDir : str = ".\\frames\\"
        self.txtDir : str = ".\\txt\\"
        self.magicNumber : int = random.randint(0,160)
        self.user = getpass.getuser()
        
        #XP colors
        bgColor : str = "#edead9"
        titleColor : str = "#2060dd"
        borderColor : str = "#2060dd"
        self.closeColor : str = "#D9544F"
        self.fullColor : str = "#a1d420"
        
        #Animation Frames
        self.animationFrames : dict = {
        "airplane" : self.loadFrames("airplane"),
        "idle1" : self.loadFrames("idle1"),
        "bike_entrance" : self.loadFrames("bike_entrance"),
        "bike_exit" : self.loadFrames("bike_exit"),
        "idle2" : self.loadFrames("idle2"),
        "music" : self.loadFrames("music"),
        "music_playing" : self.loadFrames("music_playing"),
        "music_ending" : self.loadFrames("music_ending"),
        "eepy" : self.loadFrames("eepy"),
        "check" : self.loadFrames("check"),
        "check_reverse" : self.loadFrames("check_reverse"),
        "shrink" : self.loadFrames("shrink"),
        "notes" : self.loadFrames("notes"),
        "alert" : self.loadFrames("alert"),
        "atom" : self.loadFrames("atom"),
        "eye_glass" : self.loadFrames("eye_glass"),
        "stroke" : self.loadFrames("stroke"),
        "eepy2" : self.loadFrames("eepy2"),
        "eepy2_reverse" : self.loadFrames("eepy2_reverse"),
        "tornado" : self.loadFrames("tornado"),
        "rest" : self.loadFrames("rest"),
        "rest_reverse" : self.loadFrames("rest_reverse"),
        "search" : self.loadFrames("search"),
        "print" : self.loadFrames("print"),
        "print_reverse" : self.loadFrames("print_reverse"),
        "rigor_mortis" : self.loadFrames("rigor_mortis"),
        "glasses" : self.loadFrames("glasses"),
        "think" : self.loadFrames("think"),
        "look" : self.loadFrames("look"),
        "point_up" : self.loadFrames("point_up"),
        "point_down" : self.loadFrames("point_down"),
        "point_swing" : self.loadFrames("point_swing")
        }
        
        #Root window attributes
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        
        self.screen_width = self.root.winfo_screenwidth()
        self.screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"155x180+{int(self.screen_width - self.screen_width * 0.2)}+{int(self.screen_height - self.screen_height * 0.8)}")

        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        #root XP Elements
        self.border = tk.Frame(self.root, bg=borderColor, bd=2)
        self.border.grid(row=0, column=0, sticky="nsew")
        self.border.grid_rowconfigure(0, weight=1)
        self.border.grid_columnconfigure(0, weight=1)  
        
        self.window = tk.Frame(self.border, bg=bgColor)
        self.window.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)
        self.window.grid_rowconfigure(1, weight=1)
        self.window.grid_columnconfigure(0, weight=1)

        self.titleBar = tk.Frame(self.window, bg=titleColor, height=28)
        self.titleBar.grid(row=0, column=0, sticky="ew")
        self.titleBar.grid_columnconfigure(0, weight=1)
        
        self.title = tk.Label(self.titleBar, text="MsXP - Clippy", bg=titleColor, fg="white",font=("Tahoma", 9, "bold"))
        self.title.grid(row=0, column=0, sticky="w", padx=8)
        
        self.closeImage = tk.PhotoImage(file=".//icons//Exit.png")
        self.closeButton = tk.Button(self.titleBar, image=self.closeImage, command=self.close, bg=self.closeColor, fg="white", bd=0, relief="solid", font=("Tahoma", 8, "bold"), width= 22, height= 22)
        self.closeButton.grid(row=0, column=1, padx=3, pady=2, sticky="e")
        
        #context menu
        self.contextMenu = Menu(self.root, tearoff=0)
        self.contextMenu.add_command(label="Open Spotify...", command=self.openSpotify, font=("Tahoma", 9))
        self.contextMenu.add_command(label="Open Credits...", command=self.openCredits, font=("Tahoma", 9))
        self.contextMenu.add_command(label="Feed...", command=self.Eat, font=("Tahoma", 9))
        self.contextMenu.add_command(label="Print Clippy...", command=self.Print, font=("Tahoma", 9))
        self.contextMenu.add_command(label="Note...", command=self.openNotes, font=("Tahoma", 9))
        
        #clippy :3
        self.clippy = tk.Label(self.window, bg=bgColor,padx=5,pady=5)
        self.clippy.grid(row=1, column=0, sticky="nsew")
        self.clippy.bind("<Button-3>", self.openContextMenu)
        
        #bars
        self.healthBar = tk.Frame(self.window, bg=bgColor,padx=15,pady=5)
        self.healthBar.grid(row=2, column=0, sticky="nsew")
        
        self.hTitle = tk.Label(self.healthBar,bg=bgColor, text="Hunger", font=("Tahoma", 9, "bold"))
        self.hTitle.grid(row=0, column=0, sticky="nsew",padx=2,columnspan=6)
        
        self.bars : list = []
        self.barImage = tk.PhotoImage(width=1, height=1)
        for x in range(0,6):
            bar = tk.Label(self.healthBar,image=self.barImage,bg=self.fullColor,width=15,height=15)
            self.bars.append(bar)
            bar.grid(row=1, column=x, sticky="nsew")
        
        #Dragging functionality
        self.titleBar.bind("<Button-1>", self.startMove)
        self.titleBar.bind("<B1-Motion>", self.moveWindow)
        self.title.bind("<Button-1>", self.startMove)
        self.title.bind("<B1-Motion>", self.moveWindow)
                                                       
        self.root.after(10, self.states["bike_entrance"].playSound)
        self.root.after(10, self.update)
        self.root.mainloop()
        
    def loadFrames(self,ani : str) -> list:
        #loads all frames in their respective directories
        path = Path(self.framesDir + ani)
        
        frames : list = []

        for file in sorted(path.glob("*.png")):
            frames.append(tk.PhotoImage(file=file))

        return frames
    
    def update(self) -> None:
        #switches animation based on current state
        speed : int = self.states[self.currentState].speed
        
        closing_states : list = ["bike_exit","airplane","tornado"]
        
        if self.hunger == 0 and self.currentState != "rigor_mortis":
            self.StateQueue[:] = []
            self.StateQueue.append("rigor_mortis")
            self.changeState()
            self.clippy.unbind("<Button-3>")
            self.closeButton.configure(command=self.root.destroy)
            self.currentFrame = 0
            self.animationFinished = False
        
        
        if (self.time >= random.randint(1000,2500) and (self.currentState not in closing_states)) and (self.currentState != "rigor_mortis" and self.currentState != "glasses" and self.currentState != "search"):
            self.hunger -=1
            self.time = 0
            if self.hunger == 1:
                self.starve = popupWindow("Warning","Im Starving", "error")
                
            for x in range(0,len(self.bars)):
                if x >= self.hunger:
                    self.bars[x].configure(bg=self.closeColor)
        
        if (self.currentState in closing_states) and self.animationFinished:
            self.root.destroy()
            return None
        
        if (self.currentState == "notes" or self.currentState == "think") and self.animationFinished:
            self.note()
        
        if self.currentState == "idle2" and self.repeat == self.states["idle2"].repeat and self.animationFinished:
            self.states["idle2"].repeat = random.randint(3,10)
            if self.magicNumber >= 150:
                self.StateQueue.append("point_down")
            elif self.magicNumber >= 140 and self.magicNumber < 150:
                self.StateQueue.append("point_swing")
            elif self.magicNumber >= 130 and self.magicNumber < 140:
                self.StateQueue.append("point_up")
            elif self.magicNumber >= 120 and self.magicNumber < 130:
                self.StateQueue.append("look")
            elif self.magicNumber >= 99 and self.magicNumber < 110:
                self.StateQueue.append("shrink")
            elif self.magicNumber >= 70 and self.magicNumber < 80:
                self.StateQueue.append("rest")
            elif self.magicNumber >= 60 and self.magicNumber < 70:
                self.StateQueue.append("atom")
            elif self.magicNumber >= 50 and self.magicNumber < 60:
                self.StateQueue.append("eye_glass")
            elif self.magicNumber >= 40 and self.magicNumber < 50:
                self.StateQueue.append("stroke")
            elif self.magicNumber >= 30 and self.magicNumber < 40:
                self.StateQueue.append("eepy2")
            else:
                self.StateQueue.append("eepy")
            self.magicNumber : int = random.randint(0,160)
            self.changeState()
        
        if len(self.StateQueue) == 0 and self.states[self.currentState].nextState != "":
            self.StateQueue.append(self.states[self.currentState].nextState)
            
        if len(self.StateQueue) != 0 and self.animationFinished and self.repeat >= self.states[self.currentState].repeat:
            self.animationFinished = False
            self.changeState()
        
        self.clippy.configure(image=self.animationFrames[self.currentState][self.currentFrame])
        self.increment(len(self.animationFrames[self.currentState]))
        
        if self.currentState != "rigor_mortis":
            self.time += 1
        
        self.root.after(speed, self.update)
    
    def close(self) -> None:
        #when the x button is pressed, this function calls the exit state then closes the program
        self.closeButton.configure(state="disabled")
        self.clippy.unbind("<Button-3>")
        self.StateQueue[:] = []
        coinflip : int = random.randint(0,2)
        self.currentFrame = 0
        self.animationFinished = False
        match coinflip:
            case 0:
                self.currentState = "bike_exit"
            case 1:
                self.currentState = "tornado"
            case 2:
                self.currentState = "airplane"
        self.states[self.currentState].playSound()

    def openSpotify(self) -> None:
        path = f"C:\\Users\\{self.user}\\AppData\\Roaming\\Spotify\\Spotify.exe"
        failed : bool = False
        try:
            process = subprocess.Popen(path)
        except FileNotFoundError:
            self.openError("Spotify wasn't found at install location.")
            failed = True
        except Exception as e:
            self.openError(str(e))
        self.StateQueue[:] = []
        if failed:
            self.currentState = "alert"
        else:
            self.currentState = "music"
            self.states[self.currentState].playSound()
        self.currentFrame = 0
        self.animationFinished = False
        
            
    def openCredits(self) -> None:
        try:
            process = subprocess.Popen(["notepad.exe", self.txtDir + "credits.txt"])
        except FileNotFoundError:
            self.openError("Credits wasn't found at location.")
            failed = True
        except Exception as e:
            self.openError(str(e))
        self.StateQueue[:] = []
        
        if failed:
            self.currentState = "alert"
        else:
            self.currentState = "check"
            self.states[self.currentState].playSound()
        self.currentFrame = 0
        self.animationFinished = False
    
    def openNotes(self) -> None:
        dir = os.listdir(self.txtDir)
        
        self.StateQueue[:] = []
        if len(dir) == 0:
            self.openError("No txt files in folder.")
            self.currentState = "alert"
        else:
            if random.randint(0,1):
                self.currentState = "notes"
                self.states[self.currentState].playSound()
            else:
                self.currentState = "think"
        self.currentFrame = 0
        self.animationFinished = False

        
    def note(self):
        dir = os.listdir(self.txtDir)
    
        process = subprocess.Popen(["notepad.exe", self.txtDir + dir[random.randint(0,len(dir) -1)]])
        
    def openError(self,msg = "") -> None:
        self.error = popupWindow("Error",msg, "error")
    
    def Eat(self):
        if self.currentState != "rigor_mortis" and self.hunger + 1 >= 6:
            path = ".\\food_bin\\"

            dir = os.listdir(path)

            if len(dir) == 0:
                self.openError("No txt files in food_bin.")
                self.currentState = "alert"
            else:
                for x in dir:
                    os.remove(path + x)
                self.hunger += len(dir)
                for x in range(0,len(self.bars)):
                    if x < self.hunger:
                        self.bars[x].configure(bg=self.fullColor)
                
                self.StateQueue[:] = []
                if random.randint(0,1):
                    self.currentState = "search"
                    self.states[self.currentState].playSound()
                else:
                    self.currentState = "glasses"
                    self.states[self.currentState].playSound()
            self.currentFrame = 0
            self.animationFinished = False       
           
    
    def increment(self, maxFrames) -> None:
        if self.currentFrame >= maxFrames - 1:
            self.animationFinished = True
            self.currentFrame = 0
            self.repeat += 1
        else:
            self.currentFrame += 1
    
    def changeState(self) -> None:
        self.currentState = self.StateQueue[0]
        self.animationFinished = False
        self.repeat = 0
        if self.states[self.currentState].nextState != "":
            self.StateQueue.append(self.states[self.currentState].nextState)
            
        if self.states[self.currentState].sfx != "":
            self.states[self.currentState].playSound()
        self.StateQueue.pop(0)  
    
    def Print(self):
        dir = os.listdir(self.txtDir)
        
        self.currentFrame = 0
        self.StateQueue[:] = []
        self.animationFinished = False
        
        if "clippy.txt" not in dir:
            self.openError("Clippy ASCII art missing.")
            self.currentState = "alert"
        else:
            self.currentState = "print"
            printthread = threading.Thread(target=os.startfile,
                                       args=(".\\txt\\clippy.txt", "print",),
                                       daemon=True)
            printthread.start()
        self.states[self.currentState].playSound()
        
    #draggability functionality    
    def startMove(self, event) -> None:
        self.root.x = event.x
        self.root.y = event.y

    def moveWindow(self, event) -> None:
        x = event.x_root - self.root.x
        y = event.y_root - self.root.y
        self.root.geometry(f"+{x}+{y}")
    
    #context menu functionality
    def openContextMenu(self, event) -> None:
        try:
            self.contextMenu.tk_popup(event.x_root, event.y_root)
        finally:
            self.contextMenu.grab_release()

if __name__ == "__main__":
    Main()