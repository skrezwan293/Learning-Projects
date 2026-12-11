import random as rd
from termcolor import colored
import pyfiglet

banner = pyfiglet.figlet_format("Brute Force")
print(colored(banner,"yellow"))

otp = (rd.randint(1000 , 9999))
count = 0
for i in range(1000 , 10000):
    if (i==otp):
        print(colored(f"otp matched {otp}","green"))
        print(colored(f"total try = {count}","yellow"))
        break
    count = count + 1
