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

import rich
from subprocess import run
from rich.prompt import Prompt

def clear():
    run('clear')

def main():
    clear()
    ask_nicely = Prompt.ask("Do you wish to delete the installer's temporary files since they are no longer needed?", choices=["yes", "no"], default="yes", show_default=True)
    if ask_nicely == "yes":
        run(["rm", "-rf", "~/.local/share/org.chlorid.tools.p2l/tmp-installer/"])
        print("[bold green]Done! Goodbye[/bold green]")
        sys.exit(0)

    print("[bold green]Goodbye![/bold green]")