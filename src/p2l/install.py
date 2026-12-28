from rich import print
import platform
import shutil
from rich.table import Table
from subprocess import run

MIN_STORAGE = 30 * 1024**3 # Set 30GiB as minimal storage for installation, can be overridden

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

