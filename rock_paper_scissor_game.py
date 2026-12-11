from termcolor import colored
import pyfiglet 
import random as rd

ban=pyfiglet.figlet_format("Rock Paper Scissors")
print(colored(ban, "yellow"))

x=True
n=1
while x==True:
    dicts = {"r":1,"p":2,"s":3}
    computer = (rd.randint(1,3))
    print(colored("\nChoose any one option\n r for rock\n p for paper\n s for scissors","magenta"))
    print(colored(f"Round {n}","yellow"))
    take = input("Enter: ")
    try:
        user = dicts[take]
    except KeyError:
        print(colored("Invalid Input", "red"))
        continue
    display = {1:"rock",2:"paper",3:"scissors"}

    if computer==user:
        print(colored("draw","blue"))

    elif computer==1 and user==2:
        print(colored("Match win","green",attrs=["bold"]))
    elif computer==2 and user==1:
        print(colored("Round loss","red",attrs=["bold"]))

    elif computer==1 and user==3:
        print(colored("Round loss","red",attrs=["bold"]))
    elif computer==3 and user==1:
        print(colored("Match win","green",attrs=["bold"]))

    elif computer==2 and user==3:
        print(colored("Match win","green",attrs=["bold"]))
    elif computer==3 and user==2:
        print(colored("Round loss","red",attrs=["bold"]))

    else:
        print("something wrong")

    print(
    colored("computer choose ", "blue") +
    colored(display[computer], "yellow"))
    print(
    colored("user choose ", "blue") +
    colored(display[user], "yellow"))
    
    n=n+1
    x = True


print(colored("bye","yellow"))
