HANGMAN_ASCII_ART = '''Welcome to the game Hangman
    _    _
   | |  | |
   | |__| | __ _ _ __   __ _ _ __ ___   __ _ _ __
   |  __  |/ _' | '_ \ / _' | '_ ' _ \ / _' | '_ \\
   | |  | | (_| | | | | (_| | | | | | | (_| | | | |
   |_|  |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                        __/ |
                       |___/'''


TRY_0 = '''x-------x'''

TRY_1 = '''x-------x
|
|
|
|
|'''

TRY_2 = '''x-------x
|       |
|       0
|
|
|'''

TRY_3 = '''x-------x
|       |
|       0
|       |
|
|'''

TRY_4 = '''x-------x
|       |
|       0
|      /|\\
|
|'''

TRY_5 = '''x-------x
|       |
|       0
|      /|\\
|      /
|'''


TRY_6 = '''x-------x
|       |
|       0
|      /|\\
|      / \\
|'''


# The function get letters from the user and returns if they're valid or not
def try_update_letter_guessed(letter, old_letters):
    if len(letter) > 1:
        print("X")
        print(MARK.join(sorted(old_letters)))
        print("invalid input")
        return False

    elif not letter.isalpha():
        print("X")
        print(MARK.join(sorted(old_letters)))
        print("invalid input")
        return False

    elif letter in old_letters:
        print("X")
        print(MARK.join(sorted(old_letters)))
        print("invalid input")
        return False

    else:
        old_letters.append(letter.lower())
        print("valid input")
        return True


# The function gets a letter and the old letters.
# The function returns if the letter has been guessed before.
def check_valid_input(letter, old_letters):
    result = try_update_letter_guessed(letter, old_letters)
    if result:
        if letter not in old_letters:
            return True
    else:
        return False


# The function gets the secret word and the old letters which have been guessed.
# Then, it returns the hidden words that have been guessed, including their spots.
def hidden_word(secret_word, old_letters):
    result = ""
    word = list(secret_word)
    for letter in word:
        if letter in old_letters:
            result = result + letter + " "
        else:
            result = result + "_ "

    return result


# The function gets the secret word, and the old letters.
# The function returns if the characters in secret word have been guessed
def check_win(secret_word, old_letters):
    if "_" in hidden_word(secret_word, old_letters):
        return False
    else:
        return True


# The function gets the number of tries.
# The function returns the statue based of the number.
def print_hangman(tries):
    return HANGMAN_PHOTOS[tries]


# The function gets the file path and the spot of the secret word!
# The function returns the word, and the amount of different words that are in the file.
def choose_word(file_path, index):
    diff = 0
    with open(file_path, "r") as file:
        file = file.read()
        list_of_words = file.split(" ")
        your_word = list_of_words[index - 1]

        if index > len(list_of_words):
            your_word = list_of_words[0]

        for word in list_of_words:
            if list_of_words.count(word) == 1:
                diff = diff + 1

    tup = (diff, your_word)
    return tup


def main():
    print("\nEnter index: ")
    i = int(input())
    secret_tup = choose_word(r"C:/Users/noame/Desktop/School/Hadarim/Python/Projects/Hangman words.txt", i)
    secret = secret_tup[1]

    print("\n\nLets start!\n\n")
    num_of_tries = 0
    old_letters_guessed = []
    print(print_hangman(num_of_tries))
    print("")
    print(len(secret) * ' _')

    while num_of_tries != 6:
        letter_guessed = input(str("Guess a letter: "))
        if try_update_letter_guessed(letter_guessed, old_letters_guessed):
            print(hidden_word(secret, old_letters_guessed))
            letter_check = check_win(secret, old_letters_guessed)
            if letter_check:
                print("\nWIN!!\n")
                break
            if not letter_check and letter_guessed not in secret:
                print("Wrong!")
                num_of_tries = num_of_tries + 1
                print(print_hangman(num_of_tries))
                print("")

    if num_of_tries == 6:
        print("\nLOSE!\n")


if __name__ == '__main__':
    print(HANGMAN_ASCII_ART)
    HANGMAN_PHOTOS = {0: TRY_0, 1: TRY_1, 2: TRY_2, 3: TRY_3, 4: TRY_4, 5: TRY_5, 6: TRY_6}
    MARK = "->"
    main()
    keep = True
    while keep:
        print("Would you want to play again? Y/N")
        user_want = input()
        if user_want == 'Y' or user_want == 'y':
            main()
        elif user_want == 'N' or user_want == 'n':
            print("Goodbye...")
            keep = False
