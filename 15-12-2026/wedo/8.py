raw_code = input("Enter access code: ")
cleaned_code = raw_code.strip().upper()
print("Cleaned code:", cleaned_code)
if "LAB" in cleaned_code and "-" not in cleaned_code:
    print("Accepted")
else:
    print("Rejected")
