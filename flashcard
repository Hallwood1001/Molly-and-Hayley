import random

# ---------------------------------------------------------
# Flashcard Class
# ---------------------------------------------------------
class Flashcard:
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer

    def check_answer(self, user_answer):
        """Return True if user_answer matches the flashcard answer."""
        return user_answer.strip().lower() == self.answer.strip().lower()

    def __str__(self):
        return f"Q: {self.question}  |  A: {self.answer}"


# ---------------------------------------------------------
# Functions for Menu Actions
# ---------------------------------------------------------

def add_flashcard(cards):
    """Allows the user to create a new flashcard and adds it to the list."""
    print("\n--- Add a New Flashcard ---")
    question = input("Enter the question: ").strip()
    answer = input("Enter the answer: ").strip()

    if question == "" or answer == "":
        print("Error: Question and answer cannot be empty.")
        return

    new_card = Flashcard(question, answer)
    cards.append(new_card)
    print("Flashcard added successfully!")


def view_flashcards(cards):
    """Displays all flashcards currently saved."""
    print("\n--- Your Flashcards ---")
    if len(cards) == 0:
        print("No flashcards added yet.")
        return

    for i, card in enumerate(cards):
        print(f"{i+1}. {card}")


def take_quiz(cards):
    """Runs a quiz based on the stored flashcards."""
    print("\n--- Quiz Time! ---")

    if len(cards) == 0:
        print("You have no flashcards yet! Add some before taking a quiz.")
        return

    random.shuffle(cards)
    correct = 0

    for card in cards:
        print("\nQuestion:", card.question)
        user_answer = input("Your answer: ")

        if card.check_answer(user_answer):
            print("Correct!")
            correct += 1
        else:
            print("Incorrect.")
            print("Correct answer:", card.answer)

    percentage = (correct / len(cards)) * 100
    print(f"\nQuiz completed! You scored {correct}/{len(cards)} ({percentage:.1f}%).")


# ---------------------------------------------------------
# Menu System
# ---------------------------------------------------------

def show_menu():
    print("\n====== STUDY HELPER MENU ======")
    print("1. Add a new flashcard")
    print("2. View all flashcards")
    print("3. Take a quiz")
    print("4. Exit")
    print("================================")


def main():
    flashcards = []
    running = True

    print("Welcome to the Study Helper Flashcard Program!")

    while running:
        show_menu()

        choice = input("Choose an option (1–4): ").strip()

        if choice == "1":
            add_flashcard(flashcards)
        elif choice == "2":
            view_flashcards(flashcards)
        elif choice == "3":
            take_quiz(flashcards)
        elif choice == "4":
            print("Goodbye! Happy studying!")
            running = False
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")

    return


if __name__ == "__main__":
    main()