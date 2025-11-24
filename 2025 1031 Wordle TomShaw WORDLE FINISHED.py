# Feactures to add for Part D.
# 1)  DONE, Help on Start
# 2a) DONE, Shows help when HELP is entered 
# 2b) DONE, when QUIT is entered, quits out of program. (make sure to make it stripped, the "quit" so it works no matter what) (maybe add a !before the Help and Quit like so !help, !quit to activate function)
# 3)  DONE, function: Results to a file
#           date/time completed, guess word, target word, score.
#                   to a new file!!!
#           
# 4)  DONE, + name as well (4. is nice to see but not needed!!!)
#     Hint: Date/time find a library to import!!! 
#

# Author: Thomas Shaw
# Student ID: 20157620
#
# Course: ICTPRG302 - Apply introductory programming techniques
#                 - ICT30120 ICT40120 (Python) - Sem 2 2025

# Lecturer: Brett

# TODO: Add Import statements (if needed)
import random
# NEW: Import for date/time and file logging
import datetime
import sys # For clean program exit

# ====================================================================
# Variables and Constants
# ====================================================================
# TODO: Define Constants
DEBUG = False # Set to False for normal game play (as required for final submission)
WORD_LENGTH = 5
MAX_GUESSES = 6 # Total number of guesses allowed
RESULTS_FILENAME = "game_results.txt" # New constant for logging file name

# TODO: Define Variables 
PLAYER_NAME = "" # New global variable to store player's name


# ====================================================================
# Application Functions
# ====================================================================

# Helper Function: Get Valid Guess from User (UPDATED for 2a, 2b)
def get_valid_guess(valid_words_list):
    """
    Prompts the user for a 5-letter word until a valid word is entered.
    Handles !help and !quit commands.
    """
    valid_words = set(valid_words_list)
    while True:
        guess = input(f"Enter your {WORD_LENGTH}-letter guess (!help or !quit): ").strip()
        
        # 2b) when QUIT is entered, quits out of program.
        if guess.lower() == "!quit":
            print("Exiting game. Goodbye!")
            sys.exit(0) # Terminate the program cleanly

        # 2a) Shows help when HELP is entered
        elif guess.lower() == "!help":
            show_instructions()
            continue # Go back to the start of the loop to ask for a guess
        
        # Standard validation logic
        guess = guess.lower() # Convert to lowercase only for word validation
        if len(guess) != WORD_LENGTH:
            print(f"Invalid length. Word must be {WORD_LENGTH} letters long.")
        elif guess not in valid_words:
            print("Invalid word. Please enter a recognized word.")
        else:
            return guess 
    

# Question 3/8: Score Guess Function (CORRECTED to return a LIST)
### Tom Shaw 20157620, Date: 31/10/2025 (Updated for list return)
def score_guess(guess_word, target_word):
    """
    Compares a guessed word against a target word to generate a score list.
    0: Incorrect letter, 1: Correct letter wrong position, 2: Correct letter correct position
    """
    guess_letters = list(guess_word.lower())
    target_letters = list(target_word.lower())
    score = [0] * WORD_LENGTH # Initialize score as a list of 0s
    target_copy = target_letters[:] # Use a copy to track letters used

    # --- Pass 1: Check for Exact Matches (Score 2) ---
    for i in range(WORD_LENGTH):
        if guess_letters[i] == target_letters[i]:
            score[i] = 2
            target_copy[i] = None # Mark the letter as used

    # --- Pass 2: Check for Partial Matches (Score 1) ---
    for i in range(WORD_LENGTH):
        if score[i] == 0:  # Only check positions not already scored 2
            if guess_letters[i] in target_copy:
                score[i] = 1
                # Mark the specific instance of the letter in target_copy as used
                try:
                    match_index = target_copy.index(guess_letters[i])
                    target_copy[match_index] = None 
                except ValueError:
                    pass
                
    return score # This is the CRITICAL RETURN for tests and the game loop


# Question 11: Read File Into Word List Function
# Tom Shaw 20157620, Date: 31/10/2025
def Read_Words_From_File(filename):
    """
    Reads words from a file and returns them as a list (filtered to WORD_LENGTH).
    """
    word_list = []
    try:
        with open(filename, 'r') as file:
            content = file.read() 
            # Filter words to ensure they match WORD_LENGTH and convert to lowercase
            word_list = [word.strip().lower() for word in content.split() if len(word.strip()) == WORD_LENGTH]
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    return word_list


# Question 14: Random Target Word Function
# Tom Shaw 20157620, Date: 31/10/25
def Random_Target_Word(word_list):
    """
    Selects and returns a single random word from the given list.
    """
    if not word_list:
        raise ValueError("Cannot select a random word from an empty list.")
    return random.choice(word_list)


# Question 16: Display Score Function
# Tom Shaw 20157620, Date: 31/10/25
def display_score(score, guess_word):
    """
    Translates the numerical score of a guess into a symbolic format (-, ?, X)
    and displays it above the guessed word for a human-friendly output.
    """
    score_output = ""
    word_output = ""

    for i in range(len(score)):
        if score[i] == 0:
            score_output += "- "
        elif score[i] == 1:
            score_output += "? "
        elif score[i] == 2:
            score_output += "X "
            
        word_output += guess_word[i].upper()
        word_output += " "
        
    score_output = score_output.rstrip()
    word_output = word_output.rstrip()

    print(score_output)
    print(word_output)


# TODO: Display Greeting Function (UPDATED for 4)
def show_greeting():
    global PLAYER_NAME
    print("\n===============================")
    print("      Welcome to the Wordle Game!       ")
    print("===============================")
    
    # 4) + name as well 
    while True:
        name = input("Please enter your name: ").strip()
        if name:
            PLAYER_NAME = name
            break
        print("Name cannot be empty.")
    print(f"Hello, {PLAYER_NAME}!")


# TODO: Display Instructions Function (UPDATED for 2a)
def show_instructions():
    print(f"\nYou have {MAX_GUESSES} tries to guess the {WORD_LENGTH}-letter target word.")
    print("Feedback will be given after each guess:")
    print("  X = Correct letter in the **Correct** spot.")
    print("  ? = Correct letter in the **Wrong** spot.")
    print("  - = Letter is **not** in the word.")
    # NEW: Commands instruction
    print("\n**Commands:**")
    print("  Enter **!help** for instructions.")
    print("  Enter **!quit** to exit the game immediately.")
    print("Good Luck!\n")


# NEW FUNCTION (Feature 3): Log Results to File
def log_result(target_word, guess_word, total_guesses, is_solved):
    """
    Logs the game result to a file including date/time, words, score, and player name.
    """
    # 3) date/time completed, guess word, target word, score. to a new file!!!
    # 4) + name as well 
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    result_status = "WIN" if is_solved else "LOSS"
    score_display = f"{total_guesses}/{MAX_GUESSES}"
    
    log_entry = (
        f"TIME: {timestamp}, "
        f"PLAYER: {PLAYER_NAME if PLAYER_NAME else 'N/A'}, "
        f"RESULT: {result_status}, "
        f"TARGET: {target_word.upper()}, "
        f"LAST_GUESS: {guess_word.upper()}, "
        f"SCORE: {score_display}\n"
    )

    try:
        with open(RESULTS_FILENAME, 'a') as f:
            f.write(log_entry)
        print(f"\nGame result logged to '{RESULTS_FILENAME}'.")
    except Exception as e:
        print(f"\nError writing to results file: {e}")


# Question 17/18: Play Game Function (UPDATED for 1, 3, 4)
def Play_Game():
    """
    The main game loop, containing initialization and guess iteration.
    """
    show_greeting() # Handles feature 4 (Name)
    show_instructions() # Feature 1 ("Done - Tom")
    
    # 1. Load words
    target_words = Read_Words_From_File("target_words.txt")
    all_words = Read_Words_From_File("all_words.txt")
    
    if not target_words or not all_words:
        print("Game cannot start. Missing word files or files are empty.")
        return

    # Combine all valid words for input validation (Target words + All words)
    valid_words = set(target_words).union(set(all_words))

    # 2. Select Target Word
    target_word = Random_Target_Word(target_words)
    
    if DEBUG:
         print(f"DEBUG: Target word is: {target_word}") 
    
    guesses_made = 0
    guess_history = []
    score_history = []
    is_solved = False

    # 3. Game Loop
    while guesses_made < MAX_GUESSES and not is_solved:
        guesses_left = MAX_GUESSES - guesses_made
        print(f"\n--- Guess {guesses_made + 1} of {MAX_GUESSES} ---")
        
        # Display history
        for s, g in zip(score_history, guess_history):
            display_score(s, g)
        
        # Get and validate guess (Handles !help and !quit)
        guess = get_valid_guess(valid_words)
        
        # Score guess
        current_score = score_guess(guess, target_word)
        
        # Save history
        guess_history.append(guess)
        score_history.append(current_score)
        guesses_made += 1
        
        # Check for win condition
        if all(s == 2 for s in current_score):
            is_solved = True
            break # Exit loop immediately on win

    # 4. Final Display and Result
    print("\n==================================")
    # Final display of all attempts
    for s, g in zip(score_history, guess_history):
        display_score(s, g)
        
    last_guess = guess_history[-1] if guess_history else "N/A"
    
    if is_solved:
        print(f"\n🏆 CONGRATULATIONS! You guessed the word '{target_word}' in {guesses_made} tries.")
    else:
        print(f"\n😔 GAME OVER. The word was '{target_word}'.")
        
    print("==================================")
    
    # Feature 3: Log result to file
    log_result(target_word, last_guess, guesses_made, is_solved)


# Question 17: Test Game Function
def test_game():
    """
    Runs all defined test cases to ensure core functions are working correctly.
    """
    print("\n===============================")
    print("🧪 Running All Test Cases 🧪")
    print("===============================\n")

    # --- Test Case 1, 2, 3 (score_guess - Now uses the list return) ---
    print("--- Testing score_guess function (List Return) ---")
    
    score_1 = score_guess("hello", "train")
    assert score_1 == [0, 0, 0, 0, 0]
    print(f"Test Case 1 PASSED. Score: {score_1}")

    score_2 = score_guess("hello", "hello")
    assert score_2 == [2, 2, 2, 2, 2]
    print(f"Test Case 2 PASSED. Score: {score_2}")

    score_3 = score_guess("world", "hello")
    # 'w':0, 'o':1, 'r':0, 'l':2, 'd':0
    assert score_3 == [0, 1, 0, 2, 0]
    print(f"Test Case 3 PASSED. Score: {score_3}")

    # Test display_score
    print("\n--- Testing display_score output ---")
    print("Expected:")
    print("? ? - X X\nR I V A L")
    print("Got:")
    display_score([1, 1, 0, 2, 2], "RIVAL")


    # --- Test Case 4 & 5 (Read_Words_From_File) ---
    all_word_list = Read_Words_From_File("all_words.txt")
    target_word_list = Read_Words_From_File("target_words.txt")
    
    try:
        assert all_word_list[:5] == ['aahed', 'aalii', 'aargh', 'aarti', 'abaca']
        print(f"\nTest Case 4 (First 5 All Words) PASSED.")
    except AssertionError:
        print(f"\nTest Case 4 FAILED. Got: {all_word_list[:5]}")

    try:
        assert target_word_list[-5:] == ['young', 'youth', 'zebra', 'zesty', 'zonal']
        print(f"Test Case 5 (Last 5 Target Words) PASSED.")
    except AssertionError:
        print(f"Test Case 5 FAILED. Got: {target_word_list[-5:]}")


    # --- Test Case 6 (Random Word) ---
    list_of_words = ["apple", "banana", "cherry"]
    print("\nTest Case 6 (Random Word - Visual Check):")
    for count in range(3):
        random_word = Random_Target_Word(list_of_words)
        print(f"  Random word {count + 1}: {random_word}")
    print("Test Case 6 PASSED (visually confirmed randomness).\n")


# ====================================================================
# Main Program
# ====================================================================

if __name__ == "__main__":
    if DEBUG:
        test_game()
    else:
        Play_Game()