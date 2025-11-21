import random
import string

WORDLIST_FILENAME = "words.txt"

def load_words():
    print("Loading word list from file...")
    inFile = open(WORDLIST_FILENAME, 'r')
    line = inFile.readline()
    wordlist = line.split()
    print(" ", len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    return random.choice(wordlist)

wordlist = load_words()

def has_player_won(secret_word, letters_guessed):
    for ch in secret_word:
        if ch not in letters_guessed:
            return False
    return True

def get_word_progress(secret_word, letters_guessed):
    word_progress = ""
    for letter in secret_word:
        if letter in letters_guessed:
            word_progress += letter
        else:
            word_progress += "*"
    return word_progress

def get_available_letters(letters_guessed):
    alphabets = string.ascii_lowercase
    letters_available = ""
    for ch in alphabets:
        if ch not in letters_guessed:
            letters_available += ch
    return letters_available

def letter_reveal(secret_word, available_letters):
    choose_letter = ""
    for letter in secret_word:
        if letter in available_letters:
            choose_letter += letter
    if choose_letter == "":
        return None
    revealed_letter = random.choice(choose_letter)
    return revealed_letter

def hangman(secret_word, with_help):
    print("Welcome to Hangman!")
    print(f"I am thinking of a word that is {len(secret_word)} letters long")
    guesses_left = 10
    letters_guessed = []

    while guesses_left > 0 and not has_player_won(secret_word, letters_guessed):
        print("-------------")
        print(f"You have {guesses_left} guesses left")
        print(f"Available letters: {get_available_letters(letters_guessed)}")
        guess = input("Please guess a letter: ").lower()

        if with_help and guess == "!":
            if guesses_left < 3:
                print(f"Oops! Not enough guesses left: {get_word_progress(secret_word, letters_guessed)}")
            else:
                revealed = letter_reveal(secret_word, get_available_letters(letters_guessed))
                if revealed is None:
                    print(f"No letters left to reveal: {get_word_progress(secret_word, letters_guessed)}")
                else:
                    letters_guessed.append(revealed)
                    guesses_left -= 3
                    print(f"Letter revealed: {revealed}")
                    print(get_word_progress(secret_word, letters_guessed))
        elif guess in letters_guessed:
            print(f"Oops! You've already guessed that letter: {get_word_progress(secret_word, letters_guessed)}")
        elif len(guess) != 1 or not guess.isalpha():
            if with_help:
                print(f"Oops! That is not a valid letter. Please input a letter from the alphabet or use '!' for help: {get_word_progress(secret_word, letters_guessed)}")
            else:
                print(f"Oops! That is not a valid letter. Please input a letter from the alphabet: {get_word_progress(secret_word, letters_guessed)}")
        else:
            letters_guessed.append(guess)
            if guess in secret_word:
                print(f"Good guess: {get_word_progress(secret_word, letters_guessed)}")
            else:
                if guess in "aeiou":
                    guesses_left -= 2
                else:
                    guesses_left -= 1
                print(f"Oops! That letter is not in my word: {get_word_progress(secret_word, letters_guessed)}")
    
    print("-------------")
    if has_player_won(secret_word, letters_guessed):
        unique_letters = ""
        for letter in secret_word:
            if letter not in unique_letters:
                unique_letters += letter
        total_score = (guesses_left + 4 * len(unique_letters)) + (3 * len(secret_word))
        print("Congratulations, you won!")
        print(f"Your total score for this game is: {total_score}")
    else:
        print(f"Sorry, you ran out of guesses. The word was {secret_word}")

if __name__ == "__main__":
    secret_word = choose_word(wordlist)
    with_help = True
    hangman(secret_word, with_help)
    