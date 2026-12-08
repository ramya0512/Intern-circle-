import random
import string
from collections import Counter


def number_guessing_game():

    secret_number = random.randint(1, 100)
    attempts = 5
    score = 100

    print("\n===== NUMBER GUESSING GAME =====")

    while attempts > 0:

        try:
            guess = int(input("Guess a number (1-100): "))

            if guess < 1 or guess > 100:
                print("Enter number between 1 and 100!")
                continue

            if guess == secret_number:
                print("Congratulations! Correct Guess!")
                print("Your Score:", score)
                return score

            elif guess < secret_number:
                print("Too Low!")

            else:
                print("Too High!")

            attempts -= 1
            score -= 10

            print("Attempts Remaining:", attempts)

        except ValueError:
            print("Invalid input! Enter numbers only.")

    print("\nGame Over!")
    print("Correct Number:", secret_number)
    print("Your Score:", score)

    return score


def word_counter():

    print("\n===== WORD COUNTER =====")

    try:
        with open("sample.txt", encoding="utf-8") as f:
            text = f.read().lower()

    except FileNotFoundError:
        print("File not found: sample.txt")
        return

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    counts = Counter(words)

    print("Total words:", sum(counts.values()))
    print("Unique words:", len(counts))

    print("\nTop 10 Most Common Words:")

    for word, n in counts.most_common(10):
        print(f"{word:<15}{n:>5}")


def main():

    best_score = 0

    while True:

        print("\n===== INTERN CIRCLE PROJECT =====")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":

            score = number_guessing_game()

            if score > best_score:
                best_score = score

            print("Best Score:", best_score)

        elif choice == "2":

            word_counter()

        elif choice == "3":

            print("Thank you for using our project!")
            break

        else:

            print("Invalid choice! Try again.")


main()