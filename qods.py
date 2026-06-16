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
    print_slow("Congratulations! You have successfully conquered Jerusalem.")
    exit()

def start_game():
    print_slow("Welcome to the conquest of Jerusalem!")

    # Level 1
    print_slow("\nYou are leading your army towards Jerusalem. Suddenly, you encounter a group of enemy soldiers blocking your path.")
    choice = input("Do you:\n1. Attack the enemy soldiers\n2. Try to negotiate with them\n3. Sneak past them\nYour choice: ")

    if choice == '1':
        print_slow("\nYou launch a surprise attack and defeat the enemy soldiers.")
        level_2()
    elif choice == '2':
        print_slow("\nThe enemy soldiers agree to let you pass in exchange for a truce.")
        level_2()
    elif choice == '3':
        print_slow("\nYou successfully sneak past the enemy soldiers without being noticed.")
        level_2()
    else:
        game_over()

def level_2():
    # Level 2
    print_slow("\nYou have reached the outskirts of Jerusalem. You see a large fortress guarding the city.")
    choice = input("Do you:\n1. Launch a direct assault on the fortress\n2. Try to find a weakness in the fortress\n3. Send spies to gather information\nYour choice: ")

    if choice == '1':
        print_slow("\nThe fortress is too strong. Your army suffers heavy losses...")
        game_over()
    elif choice == '2':
        print_slow("\nYou discover a hidden tunnel leading into the city.")
        level_3()
    elif choice == '3':
        print_slow("\nYour spies gather valuable information about the fortress's defenses.")
        level_3()
    else:
        game_over()

def level_3():
    # Level 3
    print_slow("\nYou are now inside the city walls. You encounter the city's commander who challenges you to a duel.")
    choice = input("Do you:\n1. Accept the duel\n2. Try to assassinate the commander\n3. Surrender and negotiate\nYour choice: ")

    if choice == '1':
        print_slow("\nYou defeat the commander in a fierce battle, demoralizing the city's defenders.")
        win_game()
    elif choice == '2':
        print_slow("\nYour assassination attempt fails, and you are captured...")
        game_over()
    elif choice == '3':
        print_slow("\nThe commander agrees to surrender the city to you in exchange for mercy.")
        win_game()
    else:
        game_over()

# Start the game
start_game()
