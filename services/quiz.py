import random


def quiz_user(words: dict):
    """
    Quiz user with 3 random words.
    """
    print("\n Quiz time! \n")

    score = 0
    random_pairs = random.sample(list(words.items()), 3)

    for eng, rus in random_pairs:
        answer = input(f"What is the translation of the word '{eng}': ").strip().lower()

        if answer == rus.lower():
            print("Correct! \n")
            score += 1
        else:
            print(f"Wrong! The correct translation is '{rus}' \n")

    print(f"Your score is {score}/3 \n")
    