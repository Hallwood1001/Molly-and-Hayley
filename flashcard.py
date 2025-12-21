import csv
import random

DATA_FILE = "flashcards.csv"


# ---------------------------------------------------------
# Flashcard Class
# ---------------------------------------------------------
class Flashcard:
    def __init__(self, question, answer, topic="General", times_asked=0, times_correct=0):
        self.question = question
        self.answer = answer
        self.topic = topic
        self.times_asked = int(times_asked)
        self.times_correct = int(times_correct)

    def check_answer(self, user_answer):
        return user_answer.strip().lower() == self.answer.strip().lower()

    def record_result(self, was_correct):
        self.times_asked += 1
        if was_correct:
            self.times_correct += 1

    def accuracy(self):
        if self.times_asked == 0:
            return 0.0
        return (self.times_correct / self.times_asked) * 100

    def to_row(self):
        return [self.question, self.answer, self.topic, str(self.times_asked), str(self.times_correct)]

    @staticmethod
    def from_row(row):
        # row format: question, answer, topic, times_asked, times_correct
        return Flashcard(row[0], row[1], row[2], row[3], row[4])

    def __str__(self):
        return f"Topic: {self.topic} | Q: {self.question} | A: {self.answer} | Acc: {self.accuracy():.1f}%"


# ---------------------------------------------------------
# File I/O (CSV Save/Load)
# ---------------------------------------------------------
def load_flashcards(filename):
    cards = []
    try:
        with open(filename, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                # skip empty lines
                if len(row) == 0:
                    continue
                # basic validation
                if len(row) != 5:
                    continue
                cards.append(Flashcard.from_row(row))
    except FileNotFoundError:
        # It's okay if the file doesn't exist yet
        pass
    return cards


def save_flashcards(filename, cards):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        for card in cards:
            writer.writerow(card.to_row())


# ---------------------------------------------------------
# Input Helpers
# ---------------------------------------------------------
def get_int_in_range(prompt, low, high):
    while True:
        val = input(prompt).strip()
        if not val.isdigit():
            print("Please enter a valid number.")
            continue
        val = int(val)
        if val < low or val > high:
            print(f"Please enter a number between {low} and {high}.")
            continue
        return val


def get_non_empty(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            print("This cannot be empty. Try again.")
        else:
            return text


# ---------------------------------------------------------
# Flashcard Management
# ---------------------------------------------------------
def add_flashcard(cards):
    print("\n--- Add a New Flashcard ---")
    topic = input("Enter a topic (or press Enter for 'General'): ").strip()
    if topic == "":
        topic = "General"

    question = get_non_empty("Enter the question: ")
    answer = get_non_empty("Enter the answer: ")

    cards.append(Flashcard(question, answer, topic))
    print("Flashcard added!")


def view_flashcards(cards):
    print("\n--- Flashcards ---")
    if len(cards) == 0:
        print("No flashcards yet.")
        return

    for i, card in enumerate(cards):
        print(f"{i + 1}. {card}")


def list_topics(cards):
    topics = set()
    for c in cards:
        topics.add(c.topic)
    return sorted(list(topics))


def view_topics(cards):
    print("\n--- Topics ---")
    topics = list_topics(cards)
    if len(topics) == 0:
        print("No topics yet (add a flashcard first).")
        return
    for i, t in enumerate(topics):
        print(f"{i + 1}. {t}")


def edit_flashcard(cards):
    print("\n--- Edit a Flashcard ---")
    if len(cards) == 0:
        print("No flashcards to edit.")
        return

    view_flashcards(cards)
    idx = get_int_in_range("Choose a flashcard number to edit: ", 1, len(cards)) - 1
    card = cards[idx]

    print("\nEditing:")
    print(card)

    new_topic = input("New topic (press Enter to keep current): ").strip()
    new_question = input("New question (press Enter to keep current): ").strip()
    new_answer = input("New answer (press Enter to keep current): ").strip()

    if new_topic != "":
        card.topic = new_topic
    if new_question != "":
        card.question = new_question
    if new_answer != "":
        card.answer = new_answer

    print("Flashcard updated!")


def delete_flashcard(cards):
    print("\n--- Delete a Flashcard ---")
    if len(cards) == 0:
        print("No flashcards to delete.")
        return

    view_flashcards(cards)
    idx = get_int_in_range("Choose a flashcard number to delete: ", 1, len(cards)) - 1
    deleted = cards.pop(idx)
    print("Deleted:")
    print(deleted)


# ---------------------------------------------------------
# Quiz Modes
# ---------------------------------------------------------
def quiz_cards(cards_to_quiz):
    """Quiz a given list of flashcards."""
    if len(cards_to_quiz) == 0:
        print("No flashcards match your quiz selection.")
        return

    random.shuffle(cards_to_quiz)
    correct = 0

    for card in cards_to_quiz:
        print(f"\n[Topic: {card.topic}]")
        print("Question:", card.question)
        user_answer = input("Your answer: ")

        was_correct = card.check_answer(user_answer)
        card.record_result(was_correct)

        if was_correct:
            print("Correct!")
            correct += 1
        else:
            print("Incorrect.")
            print("Correct answer:", card.answer)

    total = len(cards_to_quiz)
    percent = (correct / total) * 100
    print(f"\nQuiz complete! Score: {correct}/{total} ({percent:.1f}%).")


def take_quiz_all(cards):
    print("\n--- Quiz: All Cards ---")
    quiz_cards(cards)


def take_quiz_by_topic(cards):
    print("\n--- Quiz: By Topic ---")
    topics = list_topics(cards)
    if len(topics) == 0:
        print("No topics available.")
        return

    for i, t in enumerate(topics):
        print(f"{i + 1}. {t}")
    choice = get_int_in_range("Choose a topic number: ", 1, len(topics))
    chosen_topic = topics[choice - 1]

    selection = [c for c in cards if c.topic == chosen_topic]
    quiz_cards(selection)


def take_quiz_random_n(cards):
    print("\n--- Quiz: Random N Cards ---")
    if len(cards) == 0:
        print("No flashcards available.")
        return

    n = get_int_in_range(f"How many cards? (1–{len(cards)}): ", 1, len(cards))
    selection = random.sample(cards, n)
    quiz_cards(selection)


def take_quiz_hard_mode(cards):
    print("\n--- Quiz: Hard Mode (low accuracy cards) ---")
    if len(cards) == 0:
        print("No flashcards available.")
        return

    threshold = get_int_in_range("Quiz cards with accuracy BELOW what %? (0–100): ", 0, 100)
    selection = [c for c in cards if c.times_asked > 0 and c.accuracy() < threshold]

    # If user has no stats yet, let them still use hard mode by taking unasked cards
    if len(selection) == 0:
        include_unasked = input("No low-accuracy cards found. Include unasked cards instead? (y/n): ").strip().lower()
        if include_unasked == "y":
            selection = [c for c in cards if c.times_asked == 0]

    quiz_cards(selection)


def quiz_menu(cards):
    while True:
        print("\n====== QUIZ MENU ======")
        print("1. Quiz all cards")
        print("2. Quiz by topic")
        print("3. Quiz random number of cards")
        print("4. Hard mode (low accuracy)")
        print("5. Back to main menu")
        choice = input("Choose an option (1–5): ").strip()

        if choice == "1":
            take_quiz_all(cards)
        elif choice == "2":
            take_quiz_by_topic(cards)
        elif choice == "3":
            take_quiz_random_n(cards)
        elif choice == "4":
            take_quiz_hard_mode(cards)
        elif choice == "5":
            return
        else:
            print("Invalid choice. Please enter 1–5.")


# ---------------------------------------------------------
# Stats
# ---------------------------------------------------------
def show_stats(cards):
    print("\n--- Study Stats ---")
    if len(cards) == 0:
        print("No flashcards yet.")
        return

    total_asked = 0
    total_correct = 0

    for c in cards:
        total_asked += c.times_asked
        total_correct += c.times_correct

    overall = 0.0
    if total_asked != 0:
        overall = (total_correct / total_asked) * 100

    print(f"Total cards: {len(cards)}")
    print(f"Total questions answered: {total_asked}")
    print(f"Total correct answers: {total_correct}")
    print(f"Overall accuracy: {overall:.1f}%")

    # show top 3 hardest cards (lowest accuracy but asked at least once)
    asked_cards = [c for c in cards if c.times_asked > 0]
    if len(asked_cards) > 0:
        asked_cards.sort(key=lambda x: x.accuracy())
        print("\nHardest cards (lowest accuracy):")
        for c in asked_cards[:3]:
            print("-", c)


# ---------------------------------------------------------
# Main Menu
# ---------------------------------------------------------
def show_main_menu():
    print("\n====== STUDY HELPER MENU ======")
    print("1. Add a new flashcard")
    print("2. View all flashcards")
    print("3. View topics")
    print("4. Edit a flashcard")
    print("5. Delete a flashcard")
    print("6. Quiz menu")
    print("7. View stats")
    print("8. Save & Exit")
    print("================================")


def main():
    flashcards = load_flashcards(DATA_FILE)
    print("Welcome to the Study Helper Flashcard Program!")
    print(f"Loaded {len(flashcards)} flashcards from {DATA_FILE}.")

    while True:
        show_main_menu()
        choice = input("Choose an option (1–8): ").strip()

        if choice == "1":
            add_flashcard(flashcards)
        elif choice == "2":
            view_flashcards(flashcards)
        elif choice == "3":
            view_topics(flashcards)
        elif choice == "4":
            edit_flashcard(flashcards)
        elif choice == "5":
            delete_flashcard(flashcards)
        elif choice == "6":
            quiz_menu(flashcards)
        elif choice == "7":
            show_stats(flashcards)
        elif choice == "8":
            save_flashcards(DATA_FILE, flashcards)
            print(f"Saved {len(flashcards)} flashcards to {DATA_FILE}.")
            print("Goodbye! Happy studying!")
            break
        else:
            print("Invalid choice. Please enter 1–8.")


if __name__ == "__main__":
    main()
