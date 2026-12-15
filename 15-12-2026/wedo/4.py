label1 = "  Game LAB  "
label2 = "game lab"
words1 = label1.lower().split()
words2 = label2.lower().split()
n1 = " ".join(words1)
n2 = " ".join(words2)
print("Normalized Label 1:", n1)
print("Normalized Label 2:", n2)
print("Match:", n1 == n2)
print("Word Count 1:", len(words1))
print("Word Count 2:", len(words2))
