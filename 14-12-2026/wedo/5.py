fees = {"Python": 2500, "C++": 2000, "SQL": 1800}
for course, fee in fees.items():
    print(course, fee)
print(list(fees.keys()))
print(fees.get("Java", "Not offered"))
fees.update({"Python": 2700, "Git": 1200})
old_fee = fees.pop("SQL")
print(old_fee)
del fees["C++"]
for course, fee in fees.items():
    print(course, fee)
