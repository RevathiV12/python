attendee = input("Enter attendee name: ")
quantity = int(input("Enter ticket quantity: "))
price = float(input("Enter price per ticket: "))
total = quantity * price
receipt_percent = "Attendee: %s | Tickets: %d | Total: $%.2f" % (attendee, quantity, total)
receipt_format = "Attendee: {} | Tickets: {} | Total: ${:.2f}".format(attendee, quantity, total) 
receipt_fstring = f"Attendee: {attendee} | Tickets: {quantity} | Total: ${total:.2f}"
print(receipt_percent)
print(receipt_format)
print(receipt_fstring)
