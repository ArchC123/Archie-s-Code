import json
import random

FILENAME = "flashcards.json"


def load_flashcards():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def save_flashcards(flashcards):
    with open(FILENAME, "w") as file:
        json.dump(flashcards, file, indent=2)


def add_flashcard(flashcards):
    question = input("Enter the question: ")
    answer = input("Enter the answer: ")
    flashcards[question] = answer
    save_flashcards(flashcards)
    print("Flashcard added!\n")


def quiz_user(flashcards):
    if not flashcards:
        print("No flashcards available. Add some first!\n")
        return

    questions = list(flashcards.keys())
    random.shuffle(questions)

    score = 0
    for q in questions:
        print(f"\nQuestion: {q}")
        user_answer = input("Your answer: ").strip().lower()
        correct_answer = flashcards[q].strip().lower()

        if user_answer == correct_answer:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {flashcards[q]}")

    print(f"\n📊 Your Score: {score}/{len(questions)}\n")


def main():
    flashcards = load_flashcards()

    while True:
        print("=== Flashcard App ===")
        print("1. Add a Flashcard")
        print("2. Quiz Me")
        print("3. Exit\n")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_flashcard(flashcards)
        elif choice == "2":
            quiz_user(flashcards)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()