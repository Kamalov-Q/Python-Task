import random


def learn_words(words: dict):
    """
    Show 3 random word pairs
    """
    print("\n Learning new words: \n")

    random_pairs = random.sample(list(words.items()), 3)

    for eng, rus in random_pairs:
        print(f"{eng} - {rus}")

    print()
