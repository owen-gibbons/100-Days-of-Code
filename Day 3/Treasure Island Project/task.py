print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
direction = input("You come to a forking path. Do you go left or right?").lower()
if direction == "right":
    print("Ouch, a piano fell on your from the piano store that was on the right. You lose!")
else:
    lake = input("You arrive at a large lake. Do you swim through it or wait?").lower()
    if lake == "swim":
        print("You don't know how to swim and drowned. You lose!")
    else:
        door = input("You wait and are taken across by a ferry. "
                     "You now arrive at a set of three doors, one blue, one red, and one yellow. "
                     "Which do you choose?").lower()
        if door == "red":
            print("The fire that made the door red consumed you. You lose!")
        elif door == "blue":
            print("The blue door led you back into the lake, "
                  "where you still do not know how to swim. You lose!")
        else:
            print("The yellow door was full of shiny golden treasure. You win!")
