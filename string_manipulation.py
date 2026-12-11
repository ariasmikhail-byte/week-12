# Student Name: Mikhail Arias
# Course: CMP 131
# Week: 12
# Lab: 1
# Assignment: String Manipulation
# Date: 12/10/2026


# main function that runs the whole program
def main():
    # show the title
    print("*** STRING MANIPULATION PROGRAM ***")
    print()

    # get a sentence from the user
    sentence = input("Enter a sentence or phrase: ")

    # make sure the user didn't enter nothing or only spaces
    while sentence.strip() == "":
        print("Error: you have to enter some text. Try again.")
        sentence = input("Enter a sentence or phrase: ")

    # remove the spaces from the start and end
    stripped = sentence.strip()
    print()
    print('Original string: "' + sentence + '"')
    print('Stripped string: "' + stripped + '"')

    # first character uses index 0 and last character uses index -1
    print()
    print("STRING INFORMATION")
    print("First character:", stripped[0])
    print("Last character:", stripped[-1])

    # len() counts all the characters including spaces
    length = len(stripped)
    print("Number of characters:", length)

    # slicing to get parts of the string
    print()
    print("STRING SLICES")
    print("First five characters:", stripped[:5])
    print("Last five characters:", stripped[-5:])
    print("Characters from index 2 through 6:", stripped[2:7])

    # uppercase and lowercase
    print()
    print("LETTER CASE")
    print("Uppercase:", stripped.upper())
    print("Lowercase:", stripped.lower())

    # ask what to replace and what to replace it with
    print()
    old_text = input("Enter the text you want to replace: ")
    new_text = input("Enter the replacement text: ")
    new_sentence = stripped.replace(old_text, new_text)

    print()
    print("Original string:", stripped)
    print("Modified string:", new_sentence)

    # let the user know if the text wasn't in the sentence
    if old_text not in stripped:
        print("The text '" + old_text + "' was not found, so nothing was replaced.")

    # split the sentence into a list of words
    words = stripped.split()
    print()
    print("WORDS")
    print(words)
    print("Number of words:", len(words))

    # loop through the words and number them
    print()
    print("INDIVIDUAL WORDS")
    count = 1
    for word in words:
        print("Word", str(count) + ":", word)
        count = count + 1

    # done
    print()
    print("String manipulation completed successfully.")


# call main to start the program
main()
