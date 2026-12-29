# Before running this code, make sure the required libraries are installed.
# If they are not installed, run the following command:
# pip install rich termcolor pyfiglet
from rich.console import Console
from rich.panel import Panel
from rich import box
import random as rd
from termcolor import colored
import pyfiglet
console = Console()
banner = pyfiglet.figlet_format("Number Guessing")
print(colored(banner,"yellow"))
n = rd.randint(1,100)
a = 10
print(colored("Guess between 1 to 100","green"))
def resultwin():
    console.print(
                Panel(
                    "[bold bright_green]🏆 GAME WON! 🏆[/bold bright_green]\n"
                    "[yellow]Congratulations! You guessed correctly.[/yellow]",
                    title="[bold green]VICTORY[/bold green]",
                    border_style="bright_green",
                    box=box.DOUBLE,
                    expand=False,
                    padding=(1, 3)
                )
            )

def resultloss(x):
    console.print(
                Panel(
                    "[bold bright_red]💀 GAME OVER! 💀[/bold bright_red]\n"
                    "[yellow]You ran out of attempts![/yellow]\n"
                    f"[bold cyan]🎯 Correct Number: {x}[/bold cyan]",
                    title="[bold red]DEFEAT[/bold red]",
                    border_style="bright_red",
                    box=box.HEAVY,
                    expand=False,
                    padding=(1, 3)
                )
            )

while a > 0:
    if a!=1:
        print(colored(f"{a} Try left","magenta"))
        try:
            guess = int(input(colored("Enter your guess: ","blue")))
        except ValueError:
            print(colored("Invalid input! Enter a number.", "red"))
            continue
        #condition
        if guess == n:
            resultwin()
            break
        elif guess > n and 1 <= guess <= 100:
            print(colored("To High. Try Low Please","yellow"))
        elif guess < n and 1 <= guess <= 100:
            print(colored("Tow Low. Try High Please","yellow"))
        elif guess == 7777:
            a=a+2
            print(colored("Cheat Activate 💀","magenta"))
        else:
            print(colored("Invalid range! Guess between 1 and 100.","red"))
            a=a+1
    elif a==1:
        print(colored("This is your last chance","red"))
        try:
            guess = int(input(colored("Enter your guess: ","blue")))
        except ValueError:
            print(colored("Invalid input! Enter a number.", "red"))
            continue
        #condition
        if guess == n:
            resultwin()
            break
        elif guess > n and 1 <= guess <= 100:
            print(colored("To High.","yellow"))
            resultloss(n)
        elif guess < n and 1 <= guess <= 100:
            print(colored("Tow Low.","yellow"))
            resultloss(n)
        elif guess == 7777:
            a=a+2
            print(colored("Cheat Activate 💀","magenta"))
        else:
            print(colored("Invalid range! Guess between 1 and 100.","red"))
            a=a+1
    a=a-1
    print(colored("------------------------------------------------------------","yellow"))
