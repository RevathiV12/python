def get_discounted_bill(bill, discount):
    discounted = bill - (bill * discount / 100)
    return discounted

def display_bill(bill, discounted, prepaid):
    balance = discounted - prepaid
    print("Original Bill:", bill)
    print("Discounted Bill:", discounted)
    print("Prepaid Amount:", prepaid)
    print("Balance Due:", balance)

bill = 800
discount = 10
prepaid = 200

discounted_amount = get_discounted_bill(bill, discount)
display_bill(bill, discounted_amount, prepaid)
