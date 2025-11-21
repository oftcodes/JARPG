import os
import time

# Create the Saved folder next to this file
base_dir = os.path.dirname(__file__)
save_dir = os.path.join(base_dir, "Saved")
os.makedirs(save_dir, exist_ok=True)

fix = False
file = ""
user = "__guest__"
content = ""
goods = False

def signin(thng="no"):
    global goods, file, user, content
    goods = True
    if thng == "no":
        user = input("What is your username? ")
        if user == "Creator":
            print("Bad username!")
            goods = False
            return
    else:
        user = thng
    file = os.path.join(save_dir, f"{user}.txt")
    print("You have been signed in!")
    try:
        with open(file, "r") as data:
            content = data.read()
    except IOError:
        content = "restart"
        print("  --- New User ---")
    time.sleep(1.8)

def autosave(info):
    global file
    with open(file, "w") as data:
        data.write(info)

def highscoreing(score):
    global user, fix
    if fix:
        with open(os.path.join(save_dir, "__highscore__.txt"), "w") as data:
            data.write("138.5")
        with open(os.path.join(save_dir, "__bestplay__.txt"), "w") as data:
            data.write("carteRL")
    with open(os.path.join(save_dir, "__highscore__.txt"), "r") as data:
        high = data.read()
        change = False
        if score > float(high):
            change = True
    if change:
        with open(os.path.join(save_dir, "__highscore__.txt"), "w") as data:
            data.write(str(score))
        with open(os.path.join(save_dir, "__bestplay__.txt"), "w") as data:
            data.write(user)

    with open(os.path.join(save_dir, "__bestplay__.txt"), "r") as data:
        great = data.read()
    with open(os.path.join(save_dir, "__highscore__.txt"), "r") as data:
        high = data.read()
    return [high, great]
