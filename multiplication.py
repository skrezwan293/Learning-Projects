from termcolor import colored
import pyfiglet

ban = pyfiglet.figlet_format("Multiplication Table")
print(colored(ban, "green"))

def cgmean(a):

    for i in range(1, 11):
        print(colored(f"{a} X {i} = {a * i}", "cyan"))
while True:
    a = int(input(colored("...ENTER DIGIT... : ", "yellow")))
    cgmean(a)
    cont = input(colored("Do you want to continue? (y/n): ", "red"))
    if cont.lower() != 'y':
        break