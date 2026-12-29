#
# (C) chlorid@tools 2023-2027
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE
#

import sys

from pathlib import Path
from rich import print
import platform
import shutil
from rich.prompt import Prompt
from rich.table import Table
from rich.console import Console
from subprocess import run
from time import sleep
import os

MIN_STORAGE = 30 * 1024**3 # Set 30GiB as minimal storage for installation, can be overridden
P2_DIR = Path.home() / ".local/share/org.chlorid.tools.p2l"
WINE_PREFIX = P2_DIR / "wine"
WINETRICKS = Path.home() / ".local/bin/winetricks"
PLAYER2_EXE = P2_DIR / "player2.exe"

# We'll use this for the nice spinner thingy :p
console = Console()

def clear():
    run("clear")

def p2():
    print("[italic gray]>> Collecting software statistics[/italic gray]")
    distro = platform.freedesktop_os_release().get("ID")
    distro_like = platform.freedesktop_os_release().get("ID_LIKE")
    freedisk = shutil.disk_usage("/").free

    if distro_like == None:
        distro_like = platform.freedesktop_os_release().get("ID")

    table = Table(show_header=False, header_style="bold magenta")
    table.add_column("Distro Name", justify="center")
    table.add_column("Distro ID_LIKE", justify="center")
    table.add_column("Free Space", justify="center")
    table.add_row(distro, distro_like, str(freedisk))
    print(table)
    if freedisk <= MIN_STORAGE:
        print("[bold yellow on red] BEFORE CONTINUING [/bold yellow on red]")
        print("The Free Disk amount is under the recommended amount,\n You can either continue with [bold red]no support[/bold red] or cancel and clean free some storage.")
        confirm = Prompt.ask("Continue (case sensitive)", default="n", choices=["y", "n"])
        if confirm == "n":
            sys.exit()
    print("In the next step, you'll be asked for sudo permissions")
    p3()


def p3():
    clear()

    # Create directories
    P2_DIR.mkdir(parents=True, exist_ok=True)
    WINE_PREFIX.mkdir(parents=True, exist_ok=True)
    WINETRICKS.parent.mkdir(parents=True, exist_ok=True)

    # Prepare Wine environment
    env = os.environ.copy()
    env["WINEPREFIX"] = str(WINE_PREFIX)
    env["WINEARCH"] = "win64"

    with console.status("Preparing to install wine...", spinner="earth") as status:
        info = platform.freedesktop_os_release()

        distro = info.get("ID", "").lower()
        distro_like = info.get("ID_LIKE", "").lower().split()

        supported = ("debian")

        if distro not in supported and not any(
                compatible in supported for compatible in distro_like
        ):
            print("[bold yellow on red] THE WINE INSTALLATION PART WAS SKIPPED[/bold yellow on red]\n Since this system is unsupported, we don't know it's package manager and cannot install wine,\nWe will check now if Wine is installed, if it isn't, please do.")
            if shutil.which("wine") is None:
                print("[bold yellow on red]WINE WAS NOT FOUND, PLEASE INSTALL IT USING YOUR PACKAGE MANAGER[/bold yellow on red]")
        else:
            status.update("Adding i386 architecture support")
            run(["sudo", "dpkg", "--add-architecture", "i386"], check=True)
            run(["sudo", "apt", "update"], check=True)

            status.update("Installing wine")
            run([
                "sudo", "apt", "install", "-y",
                "wine", "wine32", "wine64",
                "libwine", "libwine:i386", "fonts-wine"
            ], check=True)

        status.update("Installing upstream Winetricks")

        run([
            "curl", "-fL",
            "https://raw.githubusercontent.com/Winetricks/winetricks/master/src/winetricks",
            "-o", str(WINETRICKS)
        ], check=True)

        WINETRICKS.chmod(0o755)

        status.update("Done!")

    print("[bold green]Finished![/bold green] Now configuring wineprefix")

    with console.status("Configuring wineprefix...", spinner="bouncingBar") as status:

        status.update("Creating wineprefix player2")

        run(["wineboot", "--init"], env=env, check=True)

        status.update("Done!")

    print("[bold green]Finished![/bold green] Now installing core toolboxes")

    print(
        "In the next step you may need to interact with installation dialogs. "
        "Please stay nearby."
    )

    with console.status("Installing core toolboxes", spinner="bouncingBar") as status:

        run([
            str(WINETRICKS),
            "vcrun2022",
            "webview2"
        ], env=env, check=True)

        status.update("Done!")

        sleep(1)

        status.update("Installing Player2")

        run([
            "curl", "-fL",
            "https://downloadclient.player2.game/win/player2.exe",
            "-o", str(PLAYER2_EXE)
        ], check=True)

    # Launch outside the spinner so Wine can interact with the terminal.
    run(["wine", str(PLAYER2_EXE)], env=env, check=True)

    clear()
    print("[bold green]Done![/bold green]")

