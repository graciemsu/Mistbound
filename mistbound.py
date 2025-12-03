#Mistbound - Python test-adventure game

import time
import sys

#GAME VARIABLES AND INVENTORY
inventory = []
game_running = True
player_name = ""
player_gender = ""


#character creation
def create_character():
    global player_name, player_gender

    print("Before your time in Mistbound begins, what shall the kingdom refer to you as?\n")

#gender selection
    while True:
        gender = input("Choose your gender (male/female): ").lower()
        if gender in["male", "female"]:
            player_gender = gender
            break
        else:
            print("Must enter 'male' or 'female'.")
            
#name creation
    while True:
        name = input("What is your name? : ").strip()
        if name != "" :
            player_name = name
            break
        else:
            print("You must enter a name.")

#Welcomes the completed character by name and gender specific
    
    if player_gender == 'female':
        print ("\n A fearless sheildmaiden appears, prepared for the unknown...")
    elif player_gender == 'male':
        print ("\n A fearless Norse warrior appears, prepared for the unknown...")
    print(f"\t Welcome, {player_name} of the Northern Kingdom.")

    print()


create_character()


#Asks user if they want to begin the game
#Start the game! - Intro

def start():
    print ("\n\n\n\n\n\t\t\t=======MISTBOUND=======\n")
    print ("The year is 822 AD.")
    print ("The cold winters air is rushing past you as you look acorss the fields")


def begin_game():
    while True:
        user_begin = input("Would you like to begin your journey? (yes/no) ").lower()
        if user_begin == 'yes':
            start()
            break
        elif user_begin =='no':
            print("The journey still awaits...")
        else:
            print("You must choose 'yes' or 'no'...")

begin_game()
            

