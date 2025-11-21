import time
import random
import math
import menu
from menu import lines

# Balanced Combat
BASE_CONST = 8.0
WISDOM_SCALE = 1.4
ENEMY_BASE_CONST = 7.0
ENEMY_SCALE = 1.25
CAP_FRACTION = 0.28
PROTECTION_SCALE = 6.0
HEALTH_BASE = 40.0
HEALTH_PER_WISDOM = 4.0
DROWN_INTENSITY = 5.6
# Floater must be less than dorwn intensity
FLOATER = 4.8

# Computations
def effective_wisdom(wisdom):
    return math.pow(wisdom, 0.95)

def compute_player_max_health(wisdom):
    return HEALTH_BASE + HEALTH_PER_WISDOM * wisdom

def compute_player_damage(wisdom, weapon, quiz_mult, enemy_wisdom, enemy_max_health):
    ef = effective_wisdom(wisdom)
    base = BASE_CONST + WISDOM_SCALE * ef

    # Quiz correctness multiplyer
    base *= quiz_mult
    damage_pre = base * weapon

    # Resist
    enemy_resist = enemy_wisdom / (enemy_wisdom + 40.0)
    damage_res = damage_pre * (1.0 - enemy_resist)

    damage_var = damage_res * random.uniform(0.90, 1.10)

    # cap
    cap = max(1.0, CAP_FRACTION * enemy_max_health)
    return max(1.0, min(damage_var, cap))

def compute_enemy_damage(enemy_wisdom, ext, protection, player_max_health):
    ew = effective_wisdom(enemy_wisdom)
    base = ENEMY_BASE_CONST + ENEMY_SCALE * ew

    raw = base * ext * random.uniform(0.90, 1.10)

    protect_pct = protection / (protection + PROTECTION_SCALE) if protection > 0 else 0.0
    reduced = raw * (1.0 - protect_pct)

    cap = max(0.5, CAP_FRACTION * player_max_health)
    return max(0.0, min(reduced, cap))

# Fightings

class fighting:

    def __init__(self):
        global DROWN_INTENSITY
        self.water = DROWN_INTENSITY
        self.wisdom = 1.0
        self.healthset()
        self.enemy = []
        self.win = None

    def leveling(self):
        x = 1 + self.wisdom
        total = ((x * x) / (5 * x)) / 1.5
        return round(total, 1)

    def swim(self, items):
        global FLOATER
        division = 1
        if "Piece of Bouyant Pummice" in items:
            division = FLOATER
        return self.water / division

    def opponent(self, type, updated):
        self.wisdom = updated
        bs = False
        if "y" in type:
            health = round(60 * self.leveling())
            wisdom = 8.5
            bs = True
        elif type == "Skeleton":
            health = round(8.0 + self.leveling())
            wisdom = round(1.5 + self.leveling(), 1)
        elif type == "Goblin":
            health = round(6.5 + self.leveling())
            wisdom = round(1.5 + self.leveling(), 1)
        elif type == "Golem":
            health = round(9.5 + self.leveling())
            wisdom = round(1.5 + self.leveling(), 1)

        self.enemy = [health, wisdom, bs]

    def battle(self, inventorys, ender, weapon=1.0, protection=0, player_max_health=100):
        """
        New balanced battle system using weapon and protection.
        aspects.py must call battle weapon, protection, player_max_health
        """
        menu.cleari()
        THEM_health = self.enemy[0]
        THEM_wisdom = self.enemy[1]
        is_boss = self.enemy[2]

        enemy_max_health = THEM_health
        print(menu.color(3))

        while THEM_health > 0 and self.health > 0:
            print(f"Your health: {round(self.health,1)}, Enemy health: {round(THEM_health,1)}")
            if ender:
                print("You need an Undead Flower Wreath to damage the boss!")
            time.sleep(1.5)
            quiz_mult = self.hitter()
            damage = compute_player_damage(self.wisdom, weapon, quiz_mult, THEM_wisdom, enemy_max_health)
            print(f"You strike {round(damage,1)} damage.")
            THEM_health -= damage
            if THEM_health <= 0:
                break

            if "Cool invisibility cloak" in inventorys and not ender:
                print("Your invisibility cloak blocks the enemy's attack!")
            else:
                ext = random.uniform(2.0, 2.8) if is_boss else 1.0
                damage_in = compute_enemy_damage(
                    THEM_wisdom,
                    ext,
                    protection,
                    player_max_health
                )
                print(f"The enemy strikes {round(damage_in,1)} damage.")
                self.health -= damage_in

            time.sleep(1.2)

        # Fight end
        if self.health <= 0:
            print("You have fallen in battle… but there will be more chances.")
            self.win = False
        else:
            boost = round(THEM_wisdom / 2)
            print(f"You are victorious! You gain {boost} wisdom.")
            self.wisdom += boost
            self.win = True
        menu.color(1)

    # New returns quiz multiplier
    def hitter(self):
        quiz = menu.questioning()
        qus = quiz["QUS"]
        pos = quiz["POS"]
        ans = quiz["ANS"]

        print(f"It is your turn to strike the opponent with some knoledge! Answer the question:\n{qus}")
        for i, p in enumerate(pos):
            print(f"{i+1}. {p}")

        sel = "_"
        valid = [str(i+1) for i in range(len(pos))]
        while sel not in valid:
            try:
                sel = input(">>> ")
            except KeyboardInterrupt:
                print("\nYou must finish this battle.")
                continue

        chosen = pos[int(sel)-1]
        if chosen == ans:
            print("Correct! Your attack is strong.")
            return 1.0   # full damage
        else:
            print("Incorrect! Your attack is weakened.")
            return 0.5   # half damage

    # Kept for compatibility
    def hitted(self, wiz, ext=1):
        return compute_enemy_damage(wiz, ext, 0, 100)

    def healthset(self):
        self.health = compute_player_max_health(self.wisdom)

# Winning
def won():
    print(menu.color(1))
    height = 14
    for _ in range(height):
        print()

    for i in range(len(lines) + height):
        menu.cleari()
        print("  --- Victory is yours, and you now live happily ever after. ---")
        print(menu.color(5))
        for l in range(height):
            idx = i - (height - l)
            if 0 <= idx < len(lines):
                print(lines[idx])
            else:
                print()
        print(menu.color(1))
        time.sleep(0.6)

    time.sleep(1.8)

if __name__ == "__main__":
    won()
