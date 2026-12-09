visitors = int(input())
counters = int(input())
if visitors > 10:
    print("Open another counter")
if counters == 0:
    print("Call a supervisor")
if visitors <= 10 and counters != 0:
    print("No action needed")
