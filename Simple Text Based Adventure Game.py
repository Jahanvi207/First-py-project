def game_starts():

    print("Welcome to this game.🎉")
    print("You'll find a lot of adventures.⛰️")
    print("There are two pathways you can proceed. Which one are you choosing?")
    print("1.Proceed right")
    print("2.Proceed left")
    path1 = int(input("1/2:"))
    if path1 == 1:
        valley()
    elif path1 == 2:
        garden()
    else:
        print("Inavalid choice! Try again after some time.")
        game_starts()
def valley():
    print("You've entered a mysterious valley!🚞")
    print("It's very hot in there!♨️")
    print("You come across two strange looking chests.🧰")
    print("1. You open chest1.")
    print("2. You open chest2.")
    path2 = int(input("1/2:"))
    if path2 == 1:
        print("The chest had many snakes, one bites you.🐍")
        print("You're dead.")
        print("Game over! ;(")
    elif path2 == 2:
        print("The chest was filled with rare diamonds.💎")
        print("You collect them and proceed.")
        print("Be aware next time.")
        print("You Win!")
    else:
        print("Invalid choice!Try again after some time.")
        game_starts()
def garden():
    print("You have reached a beautiful garden filled with flowers!")
    print("1. You pluck a pink colored lily.🌺")
    print("2. You pluck a red rose.🌹")
    path3 = int(input("1/2:"))
    if path3 == 1:
        print("You find what you've been looking for, a golden hammer.🔨")
        print("You win! Yay;)")
    elif path3 == 2:
        print("It was a poisonous flower.☠️")
        print("Game over!Back to start.")
    else:
        print("Invalid choice! Try again after some time.")
        game_starts()
def start_playing():
    while True:
        game_starts()
        new_game = input("Do you want to play again?(proceed/end): ")
        if new_game != "proceed":
            print("Thanks for playing🎉! Hope you enjoyed!")
            break 
start_playing()