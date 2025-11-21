import logs
import saving
import random
import time
import extras
import os
import aspects
import menu
from aspects import invalid

# Playing
def play():
    global action, rounds, signed
    player.running = True
    print(f"Hello, {saving.user} and welcome to your own world in JARPG v0.1.15!")
    time.sleep(1.8)
    if signed:
        player.continuation(saving.content)
    while player.running:
        menu.cleari()
        print("A big thanks for joining and we hope that you will enjoy your time playing.\n")
        print("Here is where you are on the local pathway:")
        print(f"{menu.color(2)}{player.show_part()}{menu.color(1)}")
        addr = rounds - 15
        if addr > 1:
            addr = 0
        if random.randint(0, rounds) > (15 + addr) and aspects.stats.wisdom <= random.randint(24, 28):
            print("""You have had the rare occurance of having gained substantial knoledge from your
time living life! This will help when it comes to conflict with others.""")
            aspects.stats.wisdom += random.choices([0.1, 0.2], weights=[3, 1], k=1)[0]
        if player.part == 12:
            print("While passing over the river crossing, you have noticed that you could go looking around through the water...")
            riving = input("Would you like to look around there? ")
            if riving in ["y", "Y", "Yes", "yes", "YES"]:
                player.river()
            else:
                print("Ok, you are not going to the river.")
        action = player.get_act()
        if player.move_from(action):
            player.movement()
        elif player.cheet and "T" in action:
            extras.won()
            player.cheet = False
        elif action == ("I"):
            player.inventory_show()
        elif action == ("Q"):
            if ("Grand Holy Token of Freedom") in player.inventory and player.part == 0:
                player.congrats()
            elif player.part == 10:
                player.boss()
            elif player.part in [4, 8, 18]:
                player.shopping()
            elif player.part == 13:
                player.enter_woods()
            elif player.part == 16:
                player.storer()
            elif player.part == 20:
                player.forger()
            else:
                print("There is no place to enter nearby.")
                time.sleep(1.8)
        elif action == ("M"):
            print("Here is the shape of the path:")
            print(player.general)
            _ = input("")
        elif action == ("E"):
            player.running = False
            if signed:
                print(f"All of your stats have been saved to {saving.user}'s account!")
            else:
                print("All of your stats have not been saved, as you are in guest mode.")
            time.sleep(1.8)
        else:
            invalid()
        rounds += 1
        if signed:
            saving.autosave(player.savings())
        best_L = saving.highscoreing(player.money)
        best_M = best_L[0]
        best_B = best_L[1]

# Slow print for affect
def print_slow(cont, fps):
    for char in cont:
        print(char, end="", flush=True)
        time.sleep(1/fps)

# Giving the main menu
def give():
    global signed
    best_L = saving.highscoreing(player.money)
    menu.best_M = best_L[0]
    menu.best_B = best_L[1]
    menu.cleari()
    menu.selection()
    if menu.doing == 1:
        menu.cleari()
        action = "_"
        play()
        give()
    elif menu.doing == 2:
        menu.cleari()
        try:
            print_slow(logs.mainlog, 16)
        except KeyboardInterrupt:
            print("\n  --- Stopping ---")
        time.sleep(1.8)
        give()
    elif menu.doing == 3:
        menu.cleari()
        signers()
        give()
    elif menu.doing == 4:
        menu.cleari()
        print("  --- Thank you for playing! ---")

# Signing in to the game
def signers():
    global signed
    good = True
    backdoor = False
    passkey = logs.passlog
    for x in range(len(passkey)):
        selc = input("Your complete verifacation passkey from Jacob: ")
        if menu.backdoor(selc):
            good, backdoor = False, True
            break
        if not selc == passkey[x]:
            good = False
            break
        menu.cleari()
    if good:
        print("Correct password!")
        if not signed:
            saving.signin()
            if saving.goods:
                signed = True
        else:
            print("  --- You are already signed in! ---")
            if saving.user == ("Creator"):
                mybe = input("Would you like to remove any user accounts from this game version, Creator? ")
                if mybe in ["Y", "y", "YES", "Yes", "yes"]:
                    gone = input("Name the account to remove: ")
                    delete = os.path.join(saving.save_dir, f"{gone}.txt")
                    os.remove(delete)
    elif backdoor:
        saving.signin(thng="Creator")
        signed = True
    else:
        print("  --- Wrong code! ---")
    time.sleep(1.8)

# Starting the game
signed = False
rounds = 0
player = aspects.game_aspects()
give()
