import pandas as pd

#TODO 1. Create a dictionary in this format:
df = pd.read_csv("nato_phonetic_alphabet.csv")
dictionary = {row.letter: row.code for (index, row) in df.iterrows()}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.


def generate_phonetic_list():
    try:
        word = input("Enter a word: ").upper()
        list_of_words = [dictionary[letter] for letter in word]
    except KeyError:
        print("Sorry, only letters of the alphabet please.")
        generate_phonetic_list()
    else:
        print(list_of_words)


generate_phonetic_list()
