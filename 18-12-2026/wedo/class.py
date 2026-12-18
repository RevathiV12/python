list1 = [1,2,3,4]
try:
    a= int(input("enter first number:"))
    b = int(input("enter second number:"))
    print(a/b)
    print(list1[43])
    resul = a/b
except ZeroDivisionError:
    print("you have entered zero as second argument")
except IndexError:
    print("index to access the element is out of range")
else:
    print("No Exception Encountered")
finally:
    print("executed during the exception and not during the exception")
