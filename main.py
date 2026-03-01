from data.words import WORDS
from services.learner import learn_words
from services.quiz import quiz_user
from services.viewer import view_all_words
from utils.input_handler import get_menu_choice


def main():
    while True:
        choice = get_menu_choice()

        if choice == "1":
            learn_words(WORDS)

        elif choice == "2":
            quiz_user(WORDS)

        elif choice == "3":
            view_all_words(WORDS)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.\n")


if __name__ == "__main__":
    main()
