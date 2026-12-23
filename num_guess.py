import random
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

best_score = 999

while True:
    clear()
    print("=" * 40)
    print("🎯  WELCOME TO NUMBER GUESSING GAME  🎯")
    print("=" * 40)
    print("1. Easy   (1 - 50,  7 Chance)")
    print("2. Medium (1 - 100, 10 Chance)")
    print("3. Hard   (1 - 200, 8 Chance)")
    print("4. Exit")
    print("=" * 40)

    level = input("Select Level (1-4): ")

    if level == "4":
        print("\nBye Bye! Phir khelne aana 👋")
        break

    if level == "1":
        max_num, chances = 50, 7
    elif level == "2":
        max_num, chances = 100, 10
    elif level == "3":
        max_num, chances = 200, 8
    else:
        print("Wrong option!")
        input("Press Enter to continue the Game...")
        continue

    number = random.randint(1, max_num)
    tries = 0

    print(f"\nI am guessing a number between 1 & {max_num} ...")
    print(f"You have to Guess It. \n You have {chances} chances. Best of Luck! 🍀")

    won = False
    while tries < chances:
        try:
            guess = int(input(f"\n[{tries+1}/{chances}] Enter your Guess: "))
        except:
            print("Arey Numbers Only...!")
            continue

        tries += 1
        bache = chances - tries

        if guess == number:
            print(f"\n🎉 CORRECT! You catch it in {tries} try.")
            if tries < best_score:
                best_score = tries
                print("🏆 New Best Score, Hurrah!")
            won = True
            break
        elif guess < number:
            print("📉 Too Low!")
        else:
            print("📈 Too High!")

        # Hint System
        diff = abs(guess - number)
        if diff <= 3:
            print("🔥 Are bahut paas hai! Jal raha hai!")
        elif diff <= 10:
            print("🙂 Thoda paas hai, lage raho!")
        else:
            print("🧊 Bahut door hai!")

        print(f"Bache hue chance: {bache}")

    if not won:
        print(f"\n😢 Chance khatam! Number tha: {number}")

    if best_score == 999:
        print("Best Score abhi tak: 0 ")
    else:
        print(f"Best Score abhi tak: {best_score}")
        
    again = input("\nDare you to Play again? Are You Ready Friend? (y/n): ").lower()
    if again != "y":
        print("Bye 👋! Did you really enjoy?")
        break