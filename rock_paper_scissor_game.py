from termcolor import colored
import pyfiglet 
import random as rd
ban=pyfiglet.figlet_format("Rock Paper Scissors")
print(colored(ban, "yellow"))
x=True
n=1
while x==True:
    dicts = {"r":-1,"p":0,"s":1}
    computer = (rd.randint(-1,1))
    print(colored("\nChoose any one option\n r for rock\n p for paper\n s for scissors","magenta"))
    print(colored(f"Round {n}","yellow"))
    take = input("Enter: ")
    try:
        user = dicts[take]
    except KeyError:
        print(colored("Invalid Input", "red"))
        continue
    display = {-1:"rock",0:"paper",1:"scissors"}
    result = computer - user
    if computer==user:
        print(colored("draw","blue"))
    elif result in (-1,2):
        print(colored("Match win","green",attrs=["bold"]))
    elif result in (1,-2):
        print(colored("Round loss","red",attrs=["bold"]))
    else:
        print("something wrong")
        continue
    print(
    colored("computer choose ", "blue") +
    colored(display[computer], "yellow"))
    print(
    colored("user choose ", "blue") +
    colored(display[user], "yellow"))  
    n=n+1
    x = True
print(colored("bye","yellow"))
