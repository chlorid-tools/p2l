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
    # Run a default startup check to see what distribution is the script running on since not all are supported
    # and some idiots that cant read will go and argue in GitHub issues if something fails
    #if platform.freedesktop_os_release().get("ID_LIKE") or platform.freedesktop_os_release().get("ID") != "debian" or "nixos":
    #   print("[bold red] Unsupported Distro[/bold red]")
    #   print(f"{platform.freedesktop_os_release().get("ID_LIKE") or platform.freedesktop_os_release().get("ID")} is not supported.\n Please open an issue on https://github.com/chlorid-tools/p2l/issues.")
    #   sys.exit()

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
    To continue, please write "I AGREE TO THE TEXT ABOVE"(in caps)
    ''')
    checkup = Prompt.ask("")
    if checkup != "I AGREE TO THE TEXT ABOVE":
        sys.exit("You have to agree to the text.")

    p2()

