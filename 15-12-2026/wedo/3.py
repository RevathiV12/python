text = input("Enter a string: ")
vowels = 0
consonants = 0
for ch in text:
    if ch in "aeiouAEIOU":
        vowels = vowels + 1
    else:
        if ch != " ":
            consonants = consonants + 1
print("Vowels:", vowels)
print("Consonants:", consonants)
