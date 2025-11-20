__author__  = "Anne Onym"
__version__ = "1.1.3"
__email__   = "namn.efternamn@elev.ga.dbgy.se"

import random
import os
import time 
#import math
#import

#import colorama

class bcolors:
    PURPLE = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    
#print("Welcome to guessing game the time is",)
def clear_screen():
    
    os.system('cls' if os.name == 'nt' else 'clear')

def play_game():
    
    answer =random.randint(1,100)
    attempt = 7

    clear_screen()
    print(f"{bcolors.BLUE}{bcolors.BOLD}WELCOME TO GUESSING GAME! Current time:{bcolors.DEFAULT}")
    while attempt >0:
        try:
            print(f"\n{bcolors.DEFAULT}{'='*50}{bcolors.DEFAULT}")
            print(f"{bcolors.RED}Försök kvar: {bcolors.BOLD}{attempt}{bcolors.DEFAULT}")
            print(f"{bcolors.DEFAULT}{'='*50}{bcolors.DEFAULT}\n")

            guess = int(input(f"Gissa talet 1-100: "))
            if guess > 100 or guess < 0:
                clear_screen()
                print(f"{bcolors.YELLOW}Sorry boss, det är  0–100! Allt över eller under är otillåtet sorry.{bcolors.DEFAULT}")
                print(f"{bcolors.GREEN}(Din Gissning : {bcolors.YELLOW}{bcolors.BOLD}{guess}{bcolors.DEFAULT}{bcolors.GREEN}){bcolors.DEFAULT}")
                continue
            clear_screen()

            if guess ==answer:
                print(f"\n{bcolors.GREEN}{bcolors.BOLD}WOW DU GISSADE RÄTT! "
                      f"({bcolors.YELLOW}{bcolors.BOLD}{guess}{bcolors.DEFAULT}{bcolors.GREEN}{bcolors.BOLD}){bcolors.DEFAULT}")
                break
            elif guess > answer:
                print(f"\n{bcolors.RED}{bcolors.BOLD}Number too high!{bcolors.DEFAULT} "
                      f"{bcolors.GREEN}(Your guess: {bcolors.YELLOW}{bcolors.BOLD}{guess}{bcolors.DEFAULT}{bcolors.GREEN}){bcolors.DEFAULT}")
            else:
                print(f"\n{bcolors.BLUE}{bcolors.BOLD}Number too low!{bcolors.DEFAULT} "
                      f"{bcolors.GREEN}(Your guess: {bcolors.YELLOW}{bcolors.BOLD}{guess}{bcolors.DEFAULT}{bcolors.GREEN}){bcolors.DEFAULT}")

            attempt -= 1

            if attempt == 0:
                print(f"\n{bcolors.RED}Game Over!  "
                      f"{bcolors.YELLOW}{bcolors.BOLD}{answer}{bcolors.DEFAULT}{bcolors.RED}.{bcolors.DEFAULT}")

        except ValueError:
            clear_screen()
            print(f"{bcolors.YELLOW}Skriv inga bokstäver! Ange ett halal nummer.{bcolors.DEFAULT}")
            print(f"{bcolors.GREEN}(Your guess: {bcolors.YELLOW}{bcolors.BOLD}{guess}{bcolors.DEFAULT}{bcolors.GREEN}){bcolors.DEFAULT}")
            continue

def main():
    
    while True:
        play_game()
        print()
        choice = input("Vill du spela igen? (y/n): ").strip().lower()
        if choice in ['y', 'yes']:
            continue
        elif choice in ['n', 'no']:
            clear_screen()
            print(f"{bcolors.PURPLE}Tack för att du spelade!{bcolors.DEFAULT}")
            break
        else:
            clear_screen()
            print(f"{bcolors.YELLOW}Esnälla säg  yes or no or y or n.{bcolors.DEFAULT}")
            continue

if __name__ == "__main__":
    main()