import random
print("🎮 WELCOME to NUMBER GUESSING GAME 🎮")


while True:
    print("\nChoose Difficulty Level")
    print("1. Easy (1-100)")
    print("2. Medium (1-1000)")
    print("3. Hard (1-10000)")


    try:
        choice = int(input("Enter your choice (1/2/3) : "))
    except ValueError:
        print("❌ Invalid choice! Easy mode selected.")
        choice = 1

    if choice == 1:
        limit = 100
    elif choice == 2:
        limit = 1000
    elif choice == 3:
        limit = 10000
    else:
        print("Invalid Choice!👾, Easy Mode selected.")
        limit = 100

    num = random.randint(1, limit)
    guesses = 0

    print(f"I have selected a number between 1 and {limit}")
    print("Try to guess it!😉")

    while True:

        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("❌ please enter a valid number.")
            continue

        if guess<1 or guess>limit:
            print(f"❌ Enter a number between 1 and {limit}.")
            continue

        guesses +=1

        if guess > num:
            print("📉 Lower number please.")

        elif guess < num:
            print("📈 Higher number please.")
        
        else:
            print("🎉 Congratulations! 👏")
            print(f"You guessed the number {num} in {guesses} attempts.")

            if guesses <= 3:
                print("🔥 Amazing! You're a guessing master!")
            elif guesses <= 7:
                print("😎 Great job!")
            else:
                print("👍 Good effort!")
            
            break


    play_again = input(f"\nDo you wanna play again? 👉👈 (yes/no):").lower()

    if play_again !="yes":
        print("Thanks for playing! 😊")
        break