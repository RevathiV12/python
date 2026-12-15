message = input()
letters = 0
digits = 0
spaces = 0
other_symbols = 0
no_spaces = ""
for ch in message:
    if ch.isalpha():
        letters += 1
        no_spaces += ch
    elif ch.isdigit():
        digits += 1
        no_spaces += ch
    elif ch == " ":
        spaces += 1
    else:
        other_symbols += 1
        no_spaces += ch
print("Letters:", letters)
print("Digits:", digits)
print("Spaces:", spaces)
print("Other symbols:", other_symbols)
print("Message without spaces:", no_spaces)
