phrase = input("Enter a phrase: ")
cleaned_phrase = phrase.lower().replace(" ", "")
if cleaned_phrase == "":
    print("No text entered")
else:
    reversed_phrase = cleaned_phrase[::-1]
    is_palindrome = (cleaned_phrase == reversed_phrase)
    print("Cleaned phrase:", cleaned_phrase)
    print("Is palindrome:", is_palindrome)
