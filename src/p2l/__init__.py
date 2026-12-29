import sys
from rich import print
from rich.prompt import Prompt
from subprocess import run
import platform
from p2l.install import p2

# cleaning mechanism cause f#ck run()
def clear():
    run("clear")

def start():
    # oh wait god would give us a better idiot if you do this, i forgot sry - Optimi

    # Run a default startup check to see what distribution is the script running on since not all are supported
    # and some idiots that cant read will go and argue in GitHub issues if something fails
    info = platform.freedesktop_os_release()

    distro = info.get("ID", "").lower()
    distro_like = info.get("ID_LIKE", "").lower().split()

    supported = ("debian")

    if distro not in supported and not any(
            compatible in supported for compatible in distro_like
    ):
        print("[bold red]Unsupported Distro[/bold red]")
        print(f"Detected: {distro} (ID_LIKE: {' '.join(distro_like) or 'None'})")
        print("Please open an issue:")
        print("https://github.com/chlorid-tools/p2l/issues")
        yn = Prompt.ask(
            "Do you still want to continue WITHOUT SUPPORT?",
            choices=["y", "n", "Y", "N"]
        )

        if yn in ("n", "N"): # I don't feel like .lower() or whatever is needed here
            sys.exit()

    clear()

    print(
        '''[bold red]
                         ,--,    
,-.----.              ,---.'|    
\\    /  \\      ,----, |   | :    
|   :    \   .'   .' \\:   : |    
|   |  .\\ :,----,'    |   ' :    
.   :  |: ||    :  .  ;   ; '    
|   |   \\ :;    |.'  /'   | |__  
|   : .   /`----'/  ; |   | :.'| 
;   | |`-'   /  ;  /  '   :    ; 
|   | ;     ;  /  /-, |   |  ./  
:   ' |    /  /  /.`| ;   : ;    
:   : :  ./__;      : |   ,/     
|   | :  |   :    .'  '---'      
`---'.|  ;   | .'                
  `---`  (C) Chlorid Contributors 2023-2027 
                  [/bold red]               
        '''
    )
    print("Welcome to P2L")
    print("---------------------------------------")
    print('''
    [bold italic yellow on red]
    Before we continue! [/bold italic yellow on red]
    P2L, Chlorid4Tools or Optimi is [bold]not[/bold] affiliated with the Player2 Team or Elefant AI LTD.
    If you get any issues, [bold italic]DO NOT REPORT THIS TO THE PLAYER2 TEAM[/bold italic].
    Report this instead to https://github.com/chlorid-tools/p2l/issues.
    To continue, please write "I AGREE TO THE TEXT I JUST READ"
    ''')
    checkup = Prompt.ask("")
    if checkup != "I AGREE TO THE TEXT I JUST READ": # idk why this update
        sys.exit("You have to agree to the text.")

    p2()

