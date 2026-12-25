# Word Counter
print("\n === Word Counter ===")
word = input("Enter a word: ")
# len() function is used to count the number of characters in the word
print(f"The word '{word}' has {len(word)} characters.")

#split() function is used to split the word into a list of words based on whitespace
split_word = word.split()
print(f"The word '{word}' is made up of {len(split_word)} words.")

print("\n")