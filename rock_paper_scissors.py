def rock_paper_scissors():
    import random

    while True:
        try:
            l1 = ['rock', 'paper', 'scissors']
            print("\n1 = rock")
            print("2 = paper")
            print("3 = scissors")

            user = int(input("Enter your choice: "))
            CHOICE = l1[user - 1]
            print("User choice is:", CHOICE)

            comp = random.choice(l1)
            print(f"System choice: {comp}")

            if CHOICE == comp:
                print("__________DRAW__________")
                break
            elif (CHOICE == 'rock' and comp == 'scissors') or \
                 (CHOICE == 'paper' and comp == 'rock') or \
                 (CHOICE == 'scissors' and comp == 'paper'):
                print("_____USER WINS_____!")
                break
            else:
                print("__________User lost & System wins!________")
                break

        except (IndexError, ValueError):
            print("----- ENTER VALID CHOICE (1, 2, or 3) -----")


def play_game():
    print("Welcome to Rock, Paper, Scissors!")
    while True:
        print("\np = play")
        print("q = quit")
        d = input("Enter your choice: ").lower()

        if d == 'p':
            rock_paper_scissors()
        elif d == 'q':
            print("_________QUITTED_______")
        else:
            print("----Invalid choice enter p or q-----")

play_game()