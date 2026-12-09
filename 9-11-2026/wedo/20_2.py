p1 = int(input())
p2 = int(input())
turn = 0

while True:
    roll = int(input())
    
    if turn % 2 == 0:
        if p1 == 0 and roll == 1:
            p1 = 1
        elif p1 == 97 and roll <= 3:
            p1 += roll
        elif p1 == 98 and roll <= 2:
            p1 += roll
        elif p1 == 99 and roll == 1:
            p1 += roll
        elif 0 < p1 < 97:
            p1 += roll
            
        print(p1, p2)
        if p1 == 100:
            print("Player 1 wins")
            break
    else:
        if p2 == 0 and roll == 1:
            p2 = 1
        elif p2 == 97 and roll <= 3:
            p2 += roll
        elif p2 == 98 and roll <= 2:
            p2 += roll
        elif p2 == 99 and roll == 1:
            p2 += roll
        elif 0 < p2 < 97:
            p2 += roll
            
        print(p1, p2)
        if p2 == 100:
            print("Player 2 wins")
            break
            
    turn += 1
