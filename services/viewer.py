def view_all_words(words: dict):
    """
    Show all word pairs.
    """
    print("\n All words: \n")

    for eng, rus in words.items():
        print(f"{eng} - {rus}")

    print()
