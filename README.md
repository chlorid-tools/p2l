> **Attention ℹ️**
>
> This project is in no way or shape affiliated with Player2 and Elefant AI.
> If you get any issues after installing the Player2 app using this script,
> please open an issue [here](https://github.com/chlorid-tools/p2l/issues) instead of
> going to the Player2 Discord server. Thank you!
>
> **Attention #2 ℹ️**
>
> Wine or any other wine-ish project does not officially support WebView2, it's a question of luck if it works or not. I couldn't find the issue.

# p2l
Player2 GNU+Linux Installer

This is a simple, barebones unofficial Python-script to install Player2(https://player2.game) on Debian-based distributions using Wine(-tricks) and a lot of coffee.
The script also can install Player2 on different distros unofficially with no support and with some features disabled.


## Distros that P2L works on
| Distribution Name | Supported Officially | Working | Notes |
|-------------------|----------------------|--------------------|-------|
| Debian(and forks like Mint or Ubuntu)            | :white_check_mark:   | :white_check_mark: |  -  |
| NixOS             | :x:                  | :large_orange_diamond: | Only works by manually installing Wine and Winetricks + manually getting the P2L binary from releases |
If your distribution is not on here, please try using P2L on it and send us your result into the issues tab.

## Usage
<details>
<summary>Way 1: Automated Script(recommended)</summary>
<br>
This script downloads the p2l binary into a temporary directory and does most of the stuff for you.

```bash
curl -fsSL https://raw.githubusercontent.com/chlorid-tools/p2l/refs/heads/main/install.sh | bash
```
</details>


<details>
<summary>Way 2: Manually downloading the binary</summary>
<br>
This way is made for distros that aren't supported by the script(like nixOS).

```bash
mkdir -p ~/.local/share/org.chlorid.tools.p2l/tmp-installer
wget -O ~/.local/share/org.chlorid.tools.p2l/tmp-installer/p2l https://github.com/chlorid-tools/p2l/releases/latest/download/p2l-linux-x86_64
chmod +x ~/.local/share/org.chlorid.tools.p2l/tmp-installer/p2l
~/.local/share/org.chlorid.tools.p2l/tmp-installer/p2l
```
This isn't really efficient so we recommend using the Way #1.
</details>

## Credits
This project is not affiliated with Player2 or Elefant AI.
(C) chlorid@tools, Optimi and P2L Contributors 2023-2027
