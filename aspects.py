import ast
import random
import time
import menu
import extras

stats = extras.fighting()
wiseness = stats.wisdom

class os:
    def system(invd):
        if invd == ('clear'):
            menu.cleari()

class game_aspects:

# Class attributes

    general = """/////00000////////////
/////00////00/////////
///0000000000//00/////
/////////00////00/////
///0000//0000000000///
/////000000//00///////
/////00///////////////"""

    # The area textures
    start = """////////0o0o0o0o0o0o0o////////
///////o0o0o0o0o0o0o0/////////
///////0o0o0o0o0o0o0o0////////
////////0o0o0o0o0o0o//////////
////////o0o0o0o0o0o0o0////////
/////////o0o0o0o0o0o0/////////
//////////o0o0o0o0o0o/////////
////////////0o0o0o////////////
//////////////////////////////"""

    trophy = """////////0o0o0o0o0o0o0o////////
///////o0o0o0o0o0o0o0/////////
///////0o0o0o0o0o0o0o0////////
////////0o0o0o0o0o0o//////////
/////////0o0o0o0o0o0//////////
///////////o0o0o0/////////////
///////////————————\//////////
//////////|VICTORY!|//////////
//////////\————————///////////"""

    shop_one = """/////////////////////////////
//////////////////////////////
////</////o0o0o0o0o0o0////////
///]S[//0o0o0o0o0o0o0o0o0o0o0o
///]H[//o0o0o0o0o0o0o0o0o0o0o0
///]O[///o0o0o0o0o0o0o0o0o0o0o
///]P[///0o0o0o0o0o0o0o0o0o0o0
////<///////0o0o0o////////////
//////////////////////////////"""

    shop_two = """/////////////////////////////
//////////////////////////////
//////////o0o0o0o0///////>////
0o0o0o0o0o0o0o0o0o0o////]S[///
o0o0o0o0o0o0o0o0o0o0o0//]H[///
0o0o0o0o0o0o0o0o0o0o0///]O[///
o0o0o0o0o0o0o0o0o0o0o///]P[///
////////////0o0o0o///////>////
//////////////////////////////"""

    along = """////////0o0o0o0o0o0o0o0o////////
///////o0o0o0o0o0o0o0/////////
///////0o0o0o0o0o0o0o0////////
////////0o0o0o0o0o0o//////////
////////o0o0o0o0o0o0o0////////
/////////o0o0o0o0o0o0/////////
/////////0o0o0o0o0o0o/////////
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////"""

    across = """//////////////////////////////
//////////////////////////////
o0o0///////0o0o0o0o0o0////////
0o0o0o0o0o0o0o0o0o0o0o0o0o0o0o
o0o0o0o0o0o0o0o0o0o0o0o0o0o0o0
0o0o0o0o0o0o0o0o0o0o0o0o0o0o0o
o0o0o0o0o0o0o0o0o0o0o0o0o0o0o0
//////0o0o0o0o////////0o0/////
//////////////////////////////"""

    turn_one = """//////////////////////////////
//////////////////////////////
////////o0o0o0o0o0////////////
0o0o0o0o0o0o0o0o0o0o0/////////
o0o0o0o0o0o0o0o0o0o0o0o///////
0o0o0o0o0o0o0o0o0o0o0o////////
o0o0o0o0o0o0o0o0o0o0o/////////
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////"""

    turn_two = """////////o0o0o0o0o0o0o0////////
///////o0o0o0o0o0o0o0/////////
///////0o0o0o0o0o0o0o0////////
////////0o0o0o0o0o0o0o0o0o0o0o
///////0o0o0o0o0o0o0o0o0o0o0o0
///////o0o0o0o0o0o0o0o0o0o0o0o
/////////0o0o0o0o0o0o0o0o0o0o0
/////////////////o0o0o0o0/////
//////////////////////////////"""

    turn_tri = """////////o0o0o0o0o0o0o0////////
///////o0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////
0o0o0///0o0o0o0o0o0o0/////////
o0o0o0o0o0o0o0o0o0o0o0////////
0o0o0o0o0o0o0o0o0o0o0o////////
0o0o0o0o00o0o0o0o0o0o/////////
//////0o0o0o0o0o0o////////////
//////////////////////////////"""

    turn_4 = """//////////////////////////////
//////////////////////////////
///////////0o0o0o0o0o0o///////
////////0o0o0o0o0o0o0o0o0o0o0o
///////0o0o0o0o0o0o0o0o0o0o0o0
///////o0o0o0o0o0o0o0o0o0o0o0o
////////o0o0o0o0o0o0o0o0o0o0o0
////////0o0o0o0o0o0o//////////
///////0o0o0o0o0o0o0o/////////"""

    turn_fork = """////////o0o0o0o0o0o0o0////////
///////o0o0o0o0o0o0o0/////////
///////0o0o0o0o0o0o0o0o///////
////////0o0o0o0o0o0o0o0o0o0o0o
///////0o0o0o0o0o0o0o0o0o0o0o0
///////o0o0o0o0o0o0o0o0o0o0o0o
////////o0o0o0o0o0o0o0o0o0o0o0
////////0o0o0o0o0o0o//////////
///////0o0o0o0o0o0o0o/////////"""

    fork = """///////////////////////////////
//////////////////////////////
///////0o0o0o0o0o0o0o0////////
0o0o0o0o0o0o0o0o0o0o0o0o0o0o0o
o0o0o0o0o0o0o0o0o0o0o0o0o0o0o0
0o0o0o0o0o0o0o0o0o0o0o0o0o0o0o
o0o0/////0o0o0o0o0o0o0/////0o0
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////"""

    branch = """////////0o0o0o0o0o0o0o0o////////
///////o0o0o0o0o0o0o0o////////
//////o0o0o0o0o0o0o0//////////
///o0o0o0o0o0o0o0o0o0/////////
o0o0o0o0o0o0o0o0o0o0o0o0o0o0o0
0o0o0o0o0o0o0o0o0o0o0o0o0o0o0o
o0o0o0o0o0o0o0o0o0o0o0o0o0o0o0
///o0o0o0o0///////////0o0/////
//////////////////////////////"""

    gate = """///////////////////////////////
///////////^]BOSS[^///////////
//////////////////////////////
//////////0o0o0o0o0o//////////
////////o0o0o0o0o0o0o0////////
/////////o0o0o0o0o0o0/////////
/////////0o0o0o0o0o0o/////////
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////"""

    river_cross = """////////o0o0o0o0o0o0//////////
/////////o0o0o0o0o0o0/////////
-~-~-@-~/0o0o0o0o0o0/-~-~-~-~-
~-~-~-~-~/0o0o0o0o0o/~-@-~-~-~
-@-~-~-~-/o0o0o0o0o0o0/-~-~-~-
~-~-@-~-~/0o0o0o0o0o0/-~-~-~-~
-~-~-~-~/0o0o0o0o0o0o/~-~-~@~-
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////"""

    forrest = """///////////////////////////////
///////////^]WOODS[^//////////
//////////////////////////////
//////////0o0o0o0o0o//////////
////////o0o0o0o0o0o0o0////////
/////////o0o0o0o0o0o0/////////
/////////0o0o0o0o0o0o/////////
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0o0////////"""

    storage = """////////0o0o0o0o0o0o0o////////
///////o0o0o0o0o0o0o0/////////
///////0o0o0o0o0o0o0o0////////
////////0o0o0o0o0o0o0/////////
////////o0o0o0o0o0o0//////////
//////////0o0o0o0/////////////
//////////////////////////////
/////////⌄]STORAGE[⌄//////////
//////////////////////////////"""

    forge = """//////////////////////////////
/////////////////////////>////
/////////0o0o0o0o0//////]F[///
0o0o0o0o0o0o0o0o0o0o0///]O[///
o0o0o0o0o0o0o0o0o0o0o0//]R[///
0o0o0o0o0o0o0o0o0o0o0///]G[///
o0o0o0o0o0o0o0o0o0o0o///]E[///
/////////o0o0o0o0o0//////>////
//////////////////////////////"""

# What the shop will buy
    taking = {
        "Few Raw ores": 10.5,
        "Few Jewels": 52.0,
        "Bundle of Crops": 18.5,
        "Few pieces of Clay": 6.5,
        "Bone": 8.5,
        "Reinfourced Crossbow": 24.5,
        "Jacket": 12.0,
        "Stick": 1.5,
        "Bottle of water": 3.0
    }

# What will heal you
    healthys = {
        "Lollypop": 1,
        "Loaf of bread": 3,
        "Bowl of tomato soup": 4,
        "Mystic potion": 18
    }

# Keys and values for map
    map = {
        0: {"W": 1},
        1: {"A": 3, "D": 2, "S": 0},
        2: {"A": 1, "D": 11},
        3: {"A": 5, "D": 1},
        4: {"A": 11},
        5: {"S": 14,"W": 6, "D": 3},
        6: {"A": 7, "D": 9, "S": 5},
        7: {"A": 8, "D": 6, "W": 19},
        8: {"D": 7},
        9: {"W": 10, "A": 6},
        10: {"S": 9},
        11: {"W": 12, "A": 2, "D": 4},
        12: {"S": 11, "W": 13},
        13: {"S": 12},
        14: {"W": 5, "A": 15},
        15: {"W": 17, "S": 16, "D": 14},
        16: {"W": 15},
        17: {"S": 15, "A": 18},
        18: {"D": 17},
        19: {"D": 20, "S": 7},
        20: {"A": 19}
    }

# Events for the forrest, dificulty, and 'yes'
    fevents = ["Nothing", "Stick", "Ores", "Gear", "Skeleton", "Goblin"]
    yesr = ["yes", "Yes", "YES", "Y", "y"]
    dificultys = 12

# Class methods
    def __init__(self):
    # Instance attributes
        self.cheet = False
        self.running = False
        self.moves = 0
        self.part = 0
        self.weapon = 1
        self.protection = 0
        self.money = round(random.uniform(5.0, 10.0), 1)
        self.item_count = 0
        self.weapon_name = ("set of fists")
        self.shopin = False
        self.stock = []
        self.inventory = []
        self.woodevent = None
        self.inside = False
        self.gainer = False
        self.storing = []
        self.storespace = 0
        self.ledgendary = 0

# Inventory functions
    def inventory_show(self):
        global wiseness
        if self.item_count == 0:
            print("You have no items,")
        else:
            self.list_items()

        print("You have " + str(round(wiseness)) + " wisdom, and a " + (self.weapon_name) + " to fight with,")
        print("Your health is at " + str(round(stats.health, 1)) + " points,")
        print("And you have " + str(self.money) + "0 in cash!")
        wold = input("Would you like to use any of your items? ")
        if wold in self.yesr:
            selc = input("The item number of the one that you want to use to heal yourself: ")
            ints = [str(x+1) for x in range(self.item_count)]
            if selc in ints:
                using = self.inventory[int(selc)-1]
                if using in self.healthys:
                    healing = self.healthys[using]
                    print(f"You use your {using} to heal youreslf by {healing} points.")
                    stats.health += healing
                    self.inventory.remove(using)
                    self.item_count -= 1
                elif using == "Energy Robe":
                    plus = round(random.uniform(8, 10))
                    print(f"You have used up your Energy Robe in order to gain {plus} wisdom!")
                    stats.wisdom += plus
                    if stats.wisdom >= 30:
                        stats.wisdom = 30
                else:
                    print("Sorry, this item cannot be equiped or eaten to gain health.")
            else:
                print("What you entered was not an item number.")
            time.sleep(1.8)

        # Equiping weapons and armour
        equipables_weapons = {
            "Wooden batton": 1.2,
            "Copper sword": 1.6,
            "Piercing sword": 2.0,
            "Crossbow": 1.8,
            "Reinforced Crossbow": 2.4
        }
        equipables_armor = {
            "Jacket": 1,
            "Suit of chainmail armour": 3,
            "Suit of steel armour": 5,
            "Shield": 2
        }

        seln = input("Would you like to equip a weapon or armor? ")
        if seln in self.yesr:
            if self.item_count == 0:
                print("You have no items to equip.")
            else:
                print("Your inventory:")
                self.list_items()

                choice = input("Enter item number to equip (or E to cancel): ")
                ints = [str(x+1) for x in range(self.item_count)]

                if choice in ints:
                    it = self.inventory[int(choice)-1]

                    if it in equipables_weapons:
                        self.weapon = equipables_weapons[it]
                        self.weapon_name = it
                        print(f"You equipped {it} as your weapon! (×{self.weapon})")

                    elif it in equipables_armor:
                        self.protection = equipables_armor[it]
                        print(f"You equipped {it} as armor! (protection {self.protection})")

                    else:
                        print("That item cannot be equipped.")

                else:
                    print("Cancelled or invalid input.")

        time.sleep(1.4)

# Listig
    def list_items(self, lister=0):
        if lister == 0:
            listing = self.inventory
        else:
            listing = lister
        for x in range(len(listing)):
            print(f"{x + 1}. You have a {listing[x]}")

# Checking the input
    def move_from(self, action):

        if ("/") in action:
            self.cheet = True
            return False

        elif action in ["S", "s"]:
            self.moves = ("S")
            return True

        elif action in ["A", "a"]:
            self.moves = ("A")
            return True

        elif action in ["D", "d"]:
            self.moves = ("D")
            return True

        elif action in ["W", "w"]:
            self.moves = ("W")
            return True

        else:
            self.moves = 0
            return False

# Movement codes
    def movement(self):
        MAP = self.map
        if self.moves in ("W", "A", "S", "D"):
            next_place = MAP.get(self.part, {}).get(self.moves)
            if next_place is not None:
                self.part = next_place
            else:
                invalid()
        else:
            invalid()

# Map display
    def show_part(self):
        global wiseness
        wiseness = stats.wisdom

        if self.part == 0:
            if "Grand Holy Token of Freedom" in self.inventory:
                return(self.trophy)
            else:
                return(self.start)

        if self.part == 1:
            return(self.fork)

        if self.part == 2:
            return(self.across)

        if self.part == 4:
            return(self.shop_two)

        if self.part == 3:
            return(self.across)

        if self.part == 5:
            return(self.turn_fork)

        if self.part == 6:
            return(self.fork)

        if self.part == 7:
            return(self.branch)

        if self.part == 8:
            return(self.shop_one)

        if self.part == 9:
            return(self.turn_tri)

        if self.part == 10:
            return(self.gate)

        if self.part == 11:
            return(self.branch)

        if self.part == 12:
            return(self.river_cross)

        if self.part == 13:
            return(self.forrest)

        if self.part == 14:
            return(self.turn_tri)

        if self.part == 15:
            return(self.turn_fork)

        if self.part == 16:
            return(self.storage)

        if self.part == 17:
            return(self.turn_one)

        if self.part == 18:
            return(self.shop_one)

        if self.part == 19:
            return(self.turn_4)

        if self.part == 20:
            return(self.forge)

# Asking the right question
    def get_act(self):
        if self.part == 18 or self.part == 8 or self.part == 4:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, (Q) to enter the shop, or (I) to view your inventory... ")
        elif self.part == 10:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, (Q) to attempt going through the boss portal, or (I) to view your inventory... ")
        elif self.part == 13:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, (Q) to look around the woods, or (I) to view your inventory... ")
        elif self.part == 16:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, (Q) to bargin for some storage space, or (I) to view your inventory... ")
        elif self.part == 20:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, (Q) to go into the forge, or (I) to view your inventory... ")
        elif self.part == 0 and "Grand Holy Token of Freedom" in self.inventory:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, (Q) to view the great achievement you have made, or (I) to view your inventory... ")
        else:
            act = input("(E) to leave, (WASD) to move, (M) to view the map, or (I) to view your inventory... ")
        return act

# Going into the shop
    def shopping(self):
        print("You enter a shop, hoping to make a bargin...")
        if self.part == 8:
            sell = True
        else:
            sell = False
        this_stock = self.stockset()

        buyer = random.randint(2, 4)
        self.shopin = True
        time.sleep(1.8)
        os.system('clear')
        while self.shopin:
            choice = input("(E) to exit the shop, (I) to check if you are able to sell an item, or (Q) to buy something... ")

            if choice == ("Q"):
                print("You decide to see what there is to buy.")
                print("\nSelect what you want to get:")

                for x in range(len(this_stock)):
                    itme = this_stock[x]
                    print(f"{x + 1}. ${itme[0]}0 for a {itme[1]},")
                selc = input("Item number: ")

                ints = [str(x + 1) for x in range(len(this_stock))]
                if not selc in ints:
                    print("This is not a valid choice.")
                else:
                    selc_chos = this_stock[int(selc) - 1]
                    selc_price = selc_chos[0]
                    selc_item = selc_chos[1]
                    self.buy(selc_item, selc_price)

            elif choice == ("I"):
                print("You have chosen to bargin to sell an item...")

                if self.item_count > 0:
                    print("\nSelect the item you want to sell")
                    self.list_items()
                    selc = input("Item number: ")
                    ints = [str(x+1) for x in range(self.item_count)]
                    if selc in ints:
                        self.selling(int(selc), buyer)
                    else:
                        print("Invalid number!")
                else:
                    print("You have no items to sell.")

            elif choice == ("E"):
                print("You decide to leave the shop.")
                self.shopin = False

# Setting the stock
    def stockset(self):
        sells = ["Lollypop", "Bottle of water", "Loaf of bread", "Bowl of tomato soup", "Jacket", "Wooden batton", "Copper sword", "Suit of chainmail armour", "Piercing sword", "Shield", "Suit of steel armour", "Crossbow", "Pack of throwing stars", "Cool invisibility cloak", "Mystic potion"]
        weights = (1, 2, 2, 3, 4, 4, 3, 3, 2, 1, 1)
        indexes = [5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
        nums = random.choices(indexes, weights=weights, k=1)
        num = nums[0]
        stockset = [[(random.randint(3, 5) * (((x * x) + 1) / 2)), sells[x]] for x in range(num)]
        return stockset

# Buying from shop
    def buy(self, item, price):
        if price > self.money:
            print("You don't have enough money to buy this, so come back later.")
        else:
            self.item_count += 1
            self.money -= price
            self.money = round(self.money, 1)
            print(f"You have bought a {item}, this now leaves you with ${self.money}0")
            self.inventory.append(item)

# Selling to shop
    def selling(self, num, pos):
        try:
            item = self.inventory[num - 1]
            if item in self.inventory and item in self.taking and random.randint(0, pos) < pos:
                price = self.taking[item]
                self.money += price
                self.money = round(self.money, 1)
                print(f"You have sold your {item}, now your money is at ${self.money}0")
                self.inventory.remove(item)
                self.item_count -= 1
            else:
                print("Sadly, the shop will not buy this item.")
        except IndexError:
            print("  --- The game just came very close to crashing, but crisis was averted! ---")

# The forrest
    def enter_woods(self):
        print("You are in the forrest...")
        self.inside = True
        depth = 1
        map = False
        amounts = [1, 2, 3, 4, 5, 6]
        weighting = [7, 6, 3, 2, 1, 1]
        self.random_event(weighting)
        time.sleep(1.8)
        os.system('clear')
        while self.inside:
            print("You are roaming around in the woods, beware of getting lost!")
            choice = input("(E) to attempt leaving, (Q) to check if there is anything interesting by you, or (I) to view your inventory... ")

            if choice == ("Q"):
                os.system('clear')
                print("You search your surroundings in hope of some possible excitement...")
                if not self.woodsround_check():
                    print("There seems not to be anything of interest around you right now though.")
                    selc = input("Do you dare to venture further in quest of possible gold or monsters to fight? ")
                    if selc in self.yesr:
                        print("You are exploring deeper...")
                        depth += 2
                        self.random_event(weighting)
                else:
                    count = 1
                    print("There seems to be something quite interesting around you in the woods right now!")
                    time.sleep(1.2)

                    if self.woodevent == ("Box"):
                        print("You have found an interesting looking box, maybe with cool stuff inside.")
                        if "Strongbox Key" in self.inventory:
                            print("Since you have a Strongbox Key in your inventory, you are able to open this mysterious box.")
                            if input("Would you like to go ahead seeing whats inside it? ") in self.yesr:
                                if "Death Token" in self.inventory:
                                    self.inventory.remove("Strongbox Key")
                                    self.inventory.append("Undead Flower Wreath")
                                    print("You now have an important item, the Undead Flower Wreath.")
                                else:
                                    print("Wait, you don't have your own Death Token yet. You cannot get the contents of the box yet.")
                        else:
                            print("Sadly, you do not have a Strongbox Key to open the box with you..")

                    elif self.woodevent == ("Stick"):
                        print("Nothing much, you have just found a stick by you. You acualy can sell this though.")
                        self.inventory.append("Stick")
                        self.item_count += count

                    elif self.woodevent == ("Ores"):
                        count = (random.choices(amounts, weights=weighting, k=1))[0]
                        print(f"You have discovered {count} raw ores, which you will probably be able to sell at the shop.")
                        for _ in range(count):
                            self.inventory.append("Few Raw ores")
                        self.item_count += count

                    elif self.woodevent == ("Gear"):
                        mybes = ["Loaf of bread", "Wooden batton", "Jacket", "Copper sword", "Shield", "Crossbow"]
                        gett = (random.choices(mybes, weights=weighting, k=1))[0]
                        print(f"You have found a mid-quality {gett} while walking around the area your in, this may be very useful!")
                        self.inventory.append(gett)
                        self.item_count += count

                    elif self.woodevent == ("Goblin") or self.woodevent == ("Skeleton"):
                        self.battler(self.woodevent)

                    else:
                        print("You have found an area that you might be able to grow some natural crops in.")
                        if "Bottle of water" in self.inventory:
                            print("Since you have a bottle of water in your inventory, you are able to do this.")
                            if input("Would you like to go ahead with it? ") in self.yesr:
                                self.inventory.remove("Bottle of water")
                                self.inventory.append("Bundle of Crops")
                                print("You now have some crops in your inventory that can be sold at the shop!")
                        else:
                            print("Sadly, you do not have a bottle of water in your inventory to help crops grow.")

                    self.random_event(weighting)
                    time.sleep(1.8)

            elif choice == ("I"):
                print("Your current inventory...")
                self.inventory_show()
                if map:
                    print("You also have a map, to help you get out!")

            elif choice == ("E"):
                print("You are attempting to find your way back to the main path...")
                outing = random.randint(1, depth)
                if outing > 3 or map:
                    print("You have sucsessfully found your way out!")
                    self.inside = False
                else:
                    print("Oh no! You have failed to find your way back, you might have journeyed too deep...")
                    if depth > 5:
                        selc = input("As a last resort, would you be interested in sacrificing all of your loot to get a map that will lead you out of the forrest? ")
                        if selc in ["yes", "Yes", "YES", "Y", "y"]:
                            print("A wise choice, you now have a map to guide yourself out.")
                            self.inventory = []
                            self.item_count = 0
                            map = True
                        else:
                            print("Well then, good luck leaving.")
                time.sleep(1.8)

            depth += random.randint(0, 1)

# Randonizing events in the forrest
    def random_event(self, weighting):
        event = (random.choices(self.fevents, weights=weighting, k=1)[0])
        if random.randint(1, self.dificultys) == 1:
            self.woodevent = "Box"
        else:
            self.woodevent = event

# Checking for events in the forrest
    def woodsround_check(self):
        current = self.woodevent
        if current == ("Nothing"):
            return False
        else:
            return True

# Going into combat
    def battler(self, opont):
        global wiseness
        backout = False
        if opont == "Boss":
            finale = True
            opont_name = ("Final Opposer, of the name Sylepotherove")
        else:
            backout = True
            finale = False
            opont_name = opont
        print(f"You are aproached by the feared {opont_name}...")
        time.sleep(1.8)
        stats.opponent(opont_name, wiseness)
        ongoing = True
        if backout:
            selc = input("Do you dare to attempt running away from this opponent? ")
            if random.randint(1, 3) == 1 and selc in self.yesr:
                print("You have sucsessfuly ran away, without any combat.")
                ongoing = False
            else:
                print("You have not been able to run away from this fight...")
            time.sleep(1.8)
        if ongoing:
            stats.battle(self.inventory, finale, self.weapon, self.protection, stats.health)
            menu.cleari()
            if stats.win == False:
                self.died()
            elif opont_name in ["Goblin", "Skeleton"]:
                print(f"You have gained some jewels from your battle with a {opont}.")
                self.inventory.append("Few Jewels")
                self.item_count += 1
                if opont == "Skeleton" and random.randint(1, 2) == 2:
                    print("... As well as a bone, that was left as they ran away in fear.")
                    self.inventory.append("Bone")
                    self.item_count += 1

# Boss fight
    def boss(self):
        global wiseness
        print("""Only those who have amassed substantial wisdom, wealth to bribe
the guards, and there own activated scripture of pottery, will pass through to meet the great lord
who lies ahead...""")
        time.sleep(3.4)
        if not "Token of Suspected Freedom" in self.inventory + self.storing:
            if self.money > 165 and wiseness > 20 and "Great Activated Pottery Scripture" in self.inventory:
                self.battler("Boss")
                if stats.win:
                    self.inventory.append("Token of Suspected Freedom")
                    print("Wait, as the dust settles you can hear Sylepotherove calling out: 'I was hired by...'")
                    print("... he takes a deep breath, 'The Central!' you are mistifyed!")
            else:
                print("Sorry, you mussn't pass yet.")
        else:
            print("You have already defeated this boss, you cannot beat him again!")
        time.sleep(1.8)

# Exploring the river
    def river(self):
        weighters = [2, 1, 5, 4, 7, 11]
        reven = ["Floats", "Jewel", "Bottle", "Clay", "Drown", "Non"]
        event = random.choices(reven, weights=weighters, k=1)[0]
        if event == "Jewel":
            print("Wow, you have had the very rare occurance of finding a few jewels in the river!")
            self.inventory.append("Few Jewels")
        elif event == "Floats":
            print("You have found a bouyant piece of pummice that can prevent you fron drowning as much in the river.")
            self.inventory.append("Piece of Bouyant Pummice")
        elif event == "Bottle":
            print("You didn't find anything in the water, but you did manage to get a water bottle. This might be useful.")
            self.inventory.append("Bottle of water")
        elif event == "Clay":
            print("You have not found anything that exciting in the water, but you did get some clay.")
            self.inventory.append("Few pieces of Clay")
        if event == "Drown":
            drowned = round((random.randint(1, 3) * stats.swim(self.inventory)), 1)
            print(f"Oh, no! You arent seeing anything down here in the water and have taken {drowned} damage from drowning.")
            stats.health -= drowned
            if stats.health <= 0:
                self.died()
        elif event == "Non":
            print("No, there is nothing for you to find down in the water.")
        else:
            self.item_count += 1

# When you end up 'Dying'
    def died(self, anounce=True):
        if anounce:
            print("Whoops, you have zero health! You are dead.")
        self.inventory = ["Death Token"]
        self.item_count = 1
        self.money = 0
        self.part = 0
        self.shopin = False
        self.inside = False
        stats.healthset()

# Getting to store items that you have
    def storer(self):
        cost = round(random.uniform(15.0, 20.0), 1)
        os.system('clear')
        print("You decide to see if you can store some of your items...")
        selc = input(f"Would you like to open up a space to leave one of your items in this safe place for ${cost}0? ")
        if selc in self.yesr:
            if self.money > cost:
                print("You have successfuly purchaced one storage space, for use at any time.")
                self.storespace += 1
                self.money -= cost
                self.money = round(self.money, 1)
                time.sleep(1.8)
                if random.randint(1, self.dificultys) == 1 and cost > 19.5:
                    print("You have also found a spare Stromgbox Key, though it is not for use in the storage system!")
                    self.inventory.append("Stromgbox Key")
            else:
                print("Sorry, you do not have enough money to buy more storage.")
        else:
            print("Ok, no extra storage needed.")

        if self.storespace <= 0:
            print("Sorry, you have no available storage space here.")
        else:
            choice = input("Do you want to take an item out of storage? ")
            if choice in self.yesr:
                self.list_items(lister=self.storing)
                selc = input("Which item from your stored inventory would you like to retrieve? ")
                ints = [str(x+1) for x in range(len(self.storing))]
                if selc in ints:
                    item = self.storing[int(selc)-1]
                    print(f"You have moved your {item} into your inventory.")
                    self.inventory.append(item)
                    self.storing.remove(item)
                    time.sleep(1.8)
                else:
                    print("Invalid number!")
            else:
                print("Ok not doing that...")

            if len(self.storing) < self.storespace and self.storespace > 0:
                choice = input("Do you want to put one of your items into storage? ")
                if choice in self.yesr:
                    self.list_items()
                    selc = input("Which item from your inventory would you like to store? ")
                    ints = [str(x+1) for x in range(len(self.inventory))]
                    if selc in ints:
                        item = self.inventory[int(selc)-1]
                        print(f"You have moved your {item} into the storage.")
                        self.storing.append(item)
                        self.inventory.remove(item)
                        time.sleep(1.8)
                    else:
                        print("Invalid number!")
                else:
                    print("Ok not doing that...")
            else:
                print("You have no free storage space.")

        time.sleep(1.8)

# Rerurning info to be saved
    def savings(self):
        return f"({self.inventory},{self.money},{self.part},{stats.wisdom},{stats.health},{self.storespace},{self.storing})"

# Continuing with your progress
    def continuation(self, statistic):
        if statistic == "restart":
            self.died(anounce=False)
        else:
            listed = ast.literal_eval(statistic)
            anventory = listed[0]
            self.money = float(listed[1])
            self.part = int(listed[2])
            stats.wisdom = float(listed[3])
            stats.health = float(listed[4])

            # Clamp saved health to max allowed by current wisdom
            try:
                maxh = extras.compute_player_max_health(stats.wisdom)
                if stats.health > maxh:
                    stats.health = maxh
            except Exception:
                pass

            self.storespace = int(listed[5])
            self.storing = listed[6]
            self.item_count = len(anventory)
            self.inventory = anventory
            self.storespace = int(listed[5])
            self.storing = listed[6]
            self.item_count = len(anventory)
            self.inventory = anventory

# The forge system
    def forger(self):
        print("You enter the forge. It glows dimly, the air filled with sparks and heat.")
        time.sleep(1.8)
        os.system('clear')

        while True:
            print("\nYou are standing before the molten furnaces of the forge.")
            choice = input("(E) to leave, (I) to view you inventory in the forge, or (Q) to begin casting... ")
            if choice == "E":
                print("You step away from the roaring heat of the forge.")
                time.sleep(1.8)
                break

            elif choice == "I":
                print("\n  --- Forge Inventory ---")
                print(f"Few pieces of Clay: {self.inventory.count('Few pieces of Clay')}")
                print(f"Jacket: {'Yes' if 'Jacket' in self.inventory else 'No'}")
                print(f"Golem heater: {self.inventory.count('Golem heater')}")
                print(f"Crossbow: {self.inventory.count('Crossbow')}")
                print(f"Shield: {self.inventory.count('Shield')}")
                print(f"Bone: {self.inventory.count('Bone')}")
                print(f"Few Jewels: {self.inventory.count('Few Jewels')}")
                time.sleep(1.8)

            elif choice == "Q":
                print("\nYou can either:")
                print("1: Create a golem with a jacket and clay.")
                print("2: Use Golem Furnaces to cast other items.")
                selc = input("Choose 1 or 2: ")

                # Option 1: Create Golem
                if selc == "1":
                    clay_count = self.inventory.count("Few pieces of Clay")
                    has_jacket = "Jacket" in self.inventory

                    if clay_count < 2 or not has_jacket:
                        print("You need at least 2 pieces of clay and a Jacket to make a golem.")
                        time.sleep(1.8)
                        continue

                    size = input("How large should the golem be? (1–5) ")
                    if size not in ["1", "2", "3", "4", "5"]:
                        print("That is not a valid size.")
                        time.sleep(1.8)
                        continue

                    size = int(size)
                    needed_clay = size * 2
                    if clay_count < needed_clay:
                        print(f"You need {needed_clay} pieces of clay to form a golem that size.")
                        time.sleep(1.8)
                        continue

                    print("You are molding the clay and sewing the Jacket around it...")
                    time.sleep(1.8)
                    for _ in range(needed_clay):
                        self.inventory.remove("Few pieces of Clay")
                    print(f"You have used {needed_clay} pieces of clay.")
                    self.inventory.remove("Jacket")
                    print("You have used your Jacket to wrap around the golem shape.")

                    print("The forge roars as you press the creation toward the flames...")
                    time.sleep(1.8)
                    print("The golem begins to tremble, suddenly it moves!")
                    time.sleep(1.8)

                    # Battle the golem
                    print("Oh no, you must now face the creature you just gave life to!")
                    self.battler("Golem")

                    if stats.win:
                        print("You have defeated the raging golem — your creation bows in its final moments.")
                        reward_jewels = min(size, 3)
                        for _ in range(reward_jewels):
                            self.inventory.append("Few Jewels")
                        print(f"You gained {reward_jewels} Few Jewels and a Golem heater from the remains!")
                        self.inventory.append("Golem heater")
                        stats.wisdom += size * 0.4
                        time.sleep(1.8)
                        print(f"You also feel slightly wiser from this creation.")
                        if size > 3 and random.randint(1, (self.dificultys / 4)) == 1 and not "Pottery Scripture" in self.inventory and not "Great Activated Pottery Scripture" in self.inventory:
                            print("Wow! You have also managed to retirve the elusive Pottery Scripture of power!")
                            self.inventory.append("Pottery Scripture")
                        else:
                            print("Of course, you were not able to gain possesion of a Pottery Scripture of power.")
                    else:
                        print("You were defeated by your own creation. It shattered the forge before vanishing...")
                    self.item_count = len(self.inventory)
                    time.sleep(1.8)

                # Option 2: Use Golem Furnaces for crafting
                elif selc == "2":
                    furnaces = self.inventory.count("Golem heater")
                    if furnaces <= 0:
                        print("You have no Golem heaters to use for casting items.")
                        time.sleep(1.8)
                        continue

                    print("You place your Golem heater beside the forge, and it glows with otherworldly energy.")
                    time.sleep(1.8)
                    print("Select what you wish to cast out of your materials:")
                    print("1. A Reinforced Crossbow with a Crossbow and Bones")
                    print("2. A Shield of Heat with a Shield and Clay")
                    print("3. Energy Cloak with a Jacket and a Few Jewels")
                    print("4. An activated Pottery Scripture by foreging your Sticks with a Pottery Scripture")
                    sub = input("Enter 1–4 or E to exit: ")

                    if sub == "1":
                        if "Crossbow" in self.inventory and "Bone" in self.inventory:
                            self.inventory.remove("Crossbow")
                            print("You have given your Crossbow to the forge...")
                            self.inventory.remove("Bone")
                            print("You have added Bone to strengthen its frame.")
                            self.inventory.remove("Golem heater")
                            print("The furnace energy fuses it together into something greater!")
                            self.inventory.append("Reinforced Crossbow")
                            print("You created a Reinforced Crossbow!")
                        else:
                            print("You lack the materials for this recipe.")

                    elif sub == "2":
                        if "Shield" in self.inventory and self.inventory.count("Few pieces of Clay") >= 1:
                            self.inventory.remove("Shield")
                            print("You have offered your Shield to the forge...")
                            self.inventory.remove("Few pieces of Clay")
                            print("You have shaped clay across its front for reinforcement.")
                            self.inventory.remove("Golem heater")
                            print("The furnace’s heat hardens it into an unyielding form.")
                            self.inventory.append("Shield of Heat")
                            print("You created a Shield of Heat!")
                        else:
                            print("You lack the materials for this recipe.")

                    elif sub == "3":
                        if "Jacket" in self.inventory and self.inventory.count("Few Jewels") >= 1:
                            self.inventory.remove("Jacket")
                            print("You have sacrificed your Jacket to the forge’s energy...")
                            self.inventory.remove("Few Jewels")
                            print("You have infused jewels into the threads of its cloth.")
                            self.inventory.remove("Golem heater")
                            print("The furnace’s magic ripples and reforms the garment.")
                            self.inventory.append("Energy Robe")
                            print("You created an Energizing Robe!")
                        else:
                            print("You lack the materials for this recipe.")

                    elif sub == "4":
                        if "Pottery Scripture" in self.inventory and self.inventory.count("Stick") >= 6:
                            self.inventory.remove("Pottery Scripture")
                            print("You have sacrificed all 6 sticks to the forge’s energy.")
                            for _ in range(6):
                                self.inventory.remove("Stick")
                            print("You have infused their life into the furnace to help the item's transformation...")
                            self.inventory.remove("Golem heater")
                            time.sleep(1.8)
                            print("The furnace’s power throbs and reforms the tablet.")
                            self.inventory.append("Great Activated Pottery Scripture")
                            print("You created your activated Pottery Scripture!")
                        else:
                            print("You lack the materials for this recipe.")

                    elif sub == "E":
                        print("You back away from the casting area.")
                        time.sleep(1.8)
                        continue
                    else:
                        print("Invalid choice.")
                    self.item_count = len(self.inventory)
            else:
                print("Invalid choice, try again.")
                time.sleep(1.2)

# The congradulations
    def congrats(self):
        print(menu.more())
        _ = input("")

# Endings
    def centrals(self):
        lives = 3
        living = True
        while lives > 0:
            self.battler("central")
            if stats.won:
                lives -= 1
            else:
                self.died()
                break
            print("You have managed to pass one level of protection that the Central has put against you!")

# Being not done
def incomplete():
    ts = [("| ", "/ ", "- ", "> ", "_ ", "< ", "- ", "\ ") for _ in range(3)]
    ts.append("| ")
    for x in range(25):
        os.system('clear')
        print("\nThis section of gameplay code in incomplete.")
        time.sleep(0.08)
        pt = ts[x]
        print(f"  --- REDIRECTING...[{pt}] ---")

# Being wrong
def invalid():
    wrong = False
    if wrong:
        print("The choice you have entered is invalid or you are unable to move that way, please try something different.")
    else:
        print("\n")

if __name__ == "__main__":
    games = game_aspects()
    games.wiseness = input("WISDOM: ")
    games.died(anounce=False)
    games.battler("Boss")
    time.sleep(1.8)
