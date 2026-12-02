""" CS128 F26 Assignment 2 Code 
w/ Gamififcation, Backtracking, and Hints

Author: Ebaad Ghaznavi
"""

import collections
import random


class LadderError(Exception):
    """ Exception class for when two words do not have a possible ladder. """
    pass


def hamming_distance(word1: str, word2: str) -> int:
    """ Returns an integer representing the Hamming distance between the two words.
    
    :param word1: first word
    :param word2: second word
    :return distance: integer representing Hamming distance between the two words
    """
    # Raise ValueError if length of inputs does not match:
    if len(word1) != len(word2):
        raise ValueError("Inputs are not equal length")

    # Comparing charachters at each index:
    distance = 0
    for i in range(0, len(word1)):
        if word1[i] != word2[i]:
            distance += 1

    return distance 


def x_length_words(words: list[str], length: int) -> list[str]:
    """ Searches inputted list for words of specified length.
    
    :param words: list of words 
    :param length: positive integer representing length of words to be found
    :return new_list: list of words from inputted list that have the specified length
    """
    new_list = []

    # For every word, if correct length append to new list:
    for word in words:
        if len(word) == length:
            new_list.append(word)

    return new_list


def shortest_ladder(word_start: str, word_end: str, words: list[str]) -> list[str]:
    """ Attempts to find the shortest possible word ladder between two words.
    
    :param word_start: first word in the desired word ladder
    :param word_end: last word in the desired word ladder
    :param words: list of all possible words
    :return ladder: list of strings representing word ladder from first word to last word
    """
    words = x_length_words(words, len(word_start))

    # Special case: If word_start and word_end inputs are identical:
    if word_start == word_end:
        return [word_start]

    # Special case: If starting or ending word are not in the word list:
    if word_start not in words or word_end not in words:
        raise LadderError("Inavlid word inputted")

    # Initialize word ladders queue(list acting as queue):
    word_ladders = [[word_start]]
    visited = [word_start]

    # While queue(list acting as queue) is not empty:
    while len(word_ladders) != 0:

        # Dequeue first partial ladder:
        ladder = word_ladders.pop(0)

        for word in words:
            # For each valid word that is 1 Hamming distance from the last word on the partial ladder:
            if hamming_distance(ladder[-1], word) == 1 and (word not in visited):

                # If word is target, append to ladder and return the shortest ladder:
                if word == word_end:
                    ladder.append(word)
                    return ladder

                # Else, copy the ladder, add it to possible ladders, and continue:
                copy = ladder.copy()
                copy.append(word)
                word_ladders.append(copy)
                visited.append(word)

    # If the queue is empty, we never found a ladder, so throw a LadderError
    raise LadderError("Word ladder does not exist")


def shortest_ladder_opt(word_start: str, word_end: str, words: list[str]) -> list[str]:
    """ Attempts to find the shortest possible word ladder between two words in a more optimized manner.
        
    :param word_start: first word in the desired word ladder
    :param word_end: last word in the desired word ladder
    :param words: list of all possible words
    :return ladder: list of strings representing word ladder from first word to last word
    """
    # Special case: If word_start and word_end inputs are identical
    if word_start == word_end:
        return [word_start]

    # Special case: If starting or ending word are not in the word list
    if word_start not in words or word_end not in words:
        raise LadderError("Inavlid word inputted")

    # Converts list of words to a set of only words of proper length:
    words = x_length_words_opt(words, len(word_start))
    words.remove(word_start)

    # Initialize word ladders queue:
    word_queue = collections.deque()
    word_queue.append(word_start)

    # Dictionary tracker:
    previous_words = {word_start: None}

    # As long as queue is not empty:
    while len(word_queue) != 0:

        # Dequeue first partial ladder:
        current_word = word_queue.popleft()

        # Generate all adjacent words:
        adjacent_words = generate_adjacent_words(current_word, words)

        for word in adjacent_words:
            words.remove(word)
            previous_words[word] = current_word

            # If word is target:
            if word == word_end:
                ladder = []
                current = word_end

                # Until you reach starter word:
                while current is not None:
                    ladder.append(current)
                    current = previous_words[current]

                ladder.reverse()
                return ladder

            word_queue.append(word)

    # If the queue is empty, we never found a ladder, so throw a LadderError
    raise LadderError("Word ladder does not exist")


def x_length_words_opt(words: list[str], length: int) -> set[str]:
    """ Searches inputted list for words of specified length in a more optimized manner.
    
    :param words: list of words 
    :param length: positive integer representing length of words to be found
    :return new_set: set of words from inputted list that have the specified length
    """
    new_set = set()

    # For every word of proper length, add to set:
    for word in words:
        if len(word) == length:
            new_set.add(word)

    return new_set


def generate_adjacent_words(word_input: str, words: set[str]) -> set[str]:
    """ Returns set of words 1 Hamming distance away from the provided word argument.
    
    :param word_input: word argument
    :param words: set of words to search through
    :return adjacent_words: set of words 1 Hamming distance away from the provided word argument
    """
    adjacent_words = set()
    alphabet = "abcdefghijklmnopqrstuvwxyz"

    # For each letter in word_input:
    for i in range(len(word_input)):

        # For every letter in the alphabet:
        for letter in alphabet:

            # Replace index with each letter of alphabet:
            new_word = word_input[:i] + letter + word_input[1 + i:]

            # If newly created word exists, add to set:
            if new_word in words and new_word != word_input:
                adjacent_words.add(new_word)

    return adjacent_words


def word_ladder_game(words_list: list[str]):
    """ Interactive word ladder game using the terminal.
    
    :param words: list of the words the game is to be played with
    """ 
    length = int(input("Enter how long our words should be: "))
    words = x_length_words_opt(words_list, length)

    # Initializing start and target words:
    while True:
        start = list(words)[random.randint(0, len(words) - 1)]
        target = list(words)[random.randint(0, len(words) - 1)]

        # Ensures start and target are not the same:
        if start != target:

            # Get shortest ladder, to ensure it exists:
            try:
                shortest_ladder = shortest_ladder_opt(start, target, words)
                print(f"Your goal is to get from {start} to {target} in {len(shortest_ladder)} steps!")
                break

            # If no shortest ladder exists for randomly selected words, continue loop:
            except LadderError:
                pass

    # Initial assignment of game variables:
    current = start
    ladder = [start]
    turn_count = 0

    while True:

        # Loop to ensure user input is valid:
        while True:
            user = input(f"Current word: {current}. Target word: {target}. Enter your next word: ")

            # Backtracking Bonus:
            if user == "B":
                if len(ladder) == 1:
                    print("Cannot rewind past the original word!")
                else:
                    ladder.pop()
                    current = ladder[-1]
                    turn_count -= 1 

            # Hint Bonus:
            elif user == "H":
                hint_ladder = shortest_ladder_opt(current, target, words)
                next_word = hint_ladder[1]
                for index in range(0, length):
                    if current[index] != next_word[index]:
                        hint = index + 1
                print(f"HINT: Try changing the letter {hint}!")

            # If user enters a word of incorrect length:
            elif len(user) != length:
                print(f"Invalid word! {user} is not {len(target)} letters long!")

            # If user enters a word that does not exist:
            elif user not in words:
                print(f"Invalid word! {user} is not a word!")

            # If user enters a word not 1 Hamming distance from current word:
            elif hamming_distance(current, user) != 1:
                print(f"Invalid word! {current} and {user} are not 1 character different!")

            # If user enters a valid word:
            else:
                break

        # Updating variables for next step in ladder:
        current = user
        ladder.append(current) 
        turn_count += 1

        # Game End:
        if current == target:

            # Converting user's word ladder into a string for formatting:
            ladder_str = ""
            for word in ladder:
                ladder_str += word + " "

            # Converting optimal word ladder into a string for formatting:
            shortest_ladder_str = ""
            for word in shortest_ladder:
                shortest_ladder_str += word + " "

            # Victory dialogue:
            print()
            print(f"You have reached {target} from {start} in {turn_count} steps!")
            print(f"Here is your word ladder: {ladder_str}")
            print(f"Here is the shortest word ladder: {shortest_ladder_str}")
            break

      
def main():
    with open("small_words.txt") as f:
        words = [line.strip() for line in f]

    word_ladder_game(words)


if __name__ == "__main__":
    main()
