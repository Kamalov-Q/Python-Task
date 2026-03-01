def get_menu_choice():
    """
    Display menu and return user choice.
    """
    print("===== Language Learning Helper ====== \n")
    print("1. Learn new words")
    print("2. Quiz")
    print("3. View all words")
    print("4. Exit")
    print()

    choice = input("Choose an option (1-4): ").strip()

    return choice
