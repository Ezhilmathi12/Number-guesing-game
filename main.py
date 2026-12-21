import random
import re
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("The cat and the dog. The cat and the bird.")

print("Text file created successfully.")

# Get a valid guess between 1 and 100
def get_guess():
    while True:
        try:
            guess = int(input("Enter your guess (1-100): "))
            if 1 <= guess <= 100:
                return guess
            print("Enter a number between 1 and 100.")
        except ValueError:
            print("Invalid input! Enter an integer.")


# Number guessing game
def guessing_game():
    secret = random.randint(1, 100)
    attempts = 0

    print("\n--- Number Guessing Game ---")
    print("Guess the secret number between 1 and 100.")

    while True:
        guess = get_guess()
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            score = max(0, 100 - (attempts - 1) * 10)
            print("Correct! You guessed the number.")
            print("Total attempts:", attempts)
            print("Your score:", score)
            break


# Count word frequencies
def count_words():
    filename = input("Enter text file name: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        words = re.findall(r"\b\w+\b", content.lower())

        if not words:
            print("The file is empty.")
            return

        frequency = {}

        for word in words:
            frequency[word] = frequency.get(word, 0) + 1

        sorted_words = sorted(
            frequency.items(),
            key=lambda item: item[1],
            reverse=True
        )

        print("Total words:", len(words))
        print("Unique words:", len(frequency))
        print("Top 5 most common words:")

        for word, count in sorted_words[:5]:
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found. Check the file name.")
    except (OSError, UnicodeError):
        print("Unable to read the file.")


# Main menu
def main():
    while True:
        print("\n--- Project 02 Menu ---")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            guessing_game()
        elif choice == "2":
            count_words()
        elif choice == "3":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid choice. Select 1-3.")


main()