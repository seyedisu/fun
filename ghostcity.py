import time

def print_slow(str):
    for char in str:
        print(char, end='', flush=True)
        time.sleep(0.05)
    print()

def game_over():
    print_slow("Game Over!")
    exit()

def win_game():
    print_slow("Congratulations! You have found your love and lived happily ever after.")
    exit()

def start_game():
    print_slow("Welcome to the city of Ghosts!")

    # Level 1
    print_slow("\nYou are walking down a dark alley. Suddenly, you see a ghost approaching you.")
    choice = input("Do you:\n1. Run away\n2. Stand your ground\n3. Try to communicate with the ghost\nYour choice: ")

    if choice == '1':
        game_over()
    elif choice == '2':
        print_slow("\nThe ghost attacks you and you faint...")
        game_over()
    elif choice == '3':
        print_slow("\nYou manage to communicate with the ghost. It tells you about a secret door leading to safety.")
        level_2()

def level_2():
    # Level 2
    print_slow("\nYou find the secret door and enter it. You are now in an ancient library.")
    choice = input("Do you:\n1. Start reading books\n2. Look for a way out\n3. Try to find something valuable\nYour choice: ")

    if choice == '1':
        print_slow("\nYou get lost in the books and forget about your mission...")
        game_over()
    elif choice == '2':
        print_slow("\nYou find an exit and continue your journey.")
        level_3()
    elif choice == '3':
        print_slow("\nYou find a magical artifact that protects you from ghosts.")
        win_game()

def level_3():
    # Level 3
    print_slow("\nYou are now in the city square. You see your love standing there, but also notice a group of hostile ghosts.")
    choice = input("Do you:\n1. Try to sneak past the ghosts\n2. Fight the ghosts\n3. Call out to your love and hope for the best\nYour choice: ")

    if choice == '1':
        print_slow("\nYou successfully sneak past the ghosts and reach your love.")
        win_game()
    elif choice == '2':
        print_slow("\nThe ghosts are too strong. You are defeated...")
        game_over()
    elif choice == '3':
        print_slow("\nYour love sees you and comes to help. Together, you defeat the ghosts.")
        win_game()

# Start the game
start_game()
