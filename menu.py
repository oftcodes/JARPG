import os
import time
import logs
import random

colors = {
    "red": "\033[0m\033[1;95m",
    "orn": "",
    "yel": "\033[0m\033[4;91m",
    "gre": "\033[32m",
    "blu": "",
    "pur": "\033[2;34m",
    "whi": "\033[3;90m"
}

doing = 0
lines = logs.endlog
best_M, best_B = "?.??", "_?_"

def color(type):
    global colors
    if type == 1:
        return colors["red"]
    if type == 2:
        return colors["gre"]
    if type == 3:
        return colors["whi"]
    if type == 4:
        return colors["pur"]
    if type == 5:
        return colors["yel"]

def selection():
    global doing
    while True:
        cleari()
        print(logs.choicelog)
        thing = input("\nWhat is it that you choose to do? ")
        if thing in logs.posslog:
            doing = int(thing)
            break
        else:
            print("You know that what you entered was invalid...")
            time.sleep(1.8)

def cleari():
    global best_M, best_B
    os.system('clear')
    print(f"{color(1)}  --- Highest Money Achieved: ${best_M}, Done By {best_B} ---\n")
    print(color(4))
    print(logs.logo)
    print(f"{color(1)}\n")

def questioning():
    return random.choice(logs.knowlog)

def backdoor(x):
    return x == "|"

def more():
    return logs.creditlog
