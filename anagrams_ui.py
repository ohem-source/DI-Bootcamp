from checker import AnagramChecker

checker = AnagramChecker()

while True:
    print("\n--- ANAGRAM CHECKER ---")
    print("1. Enter a word")
    print("2. Exit")

    choice = input("Choose an option: ")

    if choice == "2":
        print("Goodbye!")
        break

    if choice != "1":
        print("Invalid choice.")
        continue

    user_word = input("Enter a word: ").strip()

    if " " in user_word:
        print("Error: Only one word allowed.")
        continue

    if not user_word.isalpha():
        print("Error: Only alphabetic characters allowed.")
        continue

    if not checker.is_valid_word(user_word):
        print("This is not a valid English word.")
        continue

    anagrams = checker.get_anagrams(user_word)

    print(f"\nYOUR WORD: \"{user_word.upper()}\"")
    print("This is a valid English word.")
    print("Anagrams for your word:", ", ".join(anagrams) if anagrams else "None.")
