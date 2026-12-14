st = ((101, "Aman", 98), (102, "Geet", 95), (103, "Sahil", 87), (104, "Pawan", 79))
print("First Record:", st[0])
print("Name in First Record:", st[0][1])
print("Marks in Last Record:", st[-1][2])
print("S_No Roll_No Name  Marks")
for i in range(len(st)):
    print(i + 1, "\t", st[i][0], "\t", st[i][1], "\t", st[i][2])
