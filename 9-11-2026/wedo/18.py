qty = int(input())
price = float(input())

subtotal = qty * price

if subtotal >= 2000:
    discount = subtotal * 0.10
elif subtotal >= 1000:
    discount = subtotal * 0.05
else:
    discount = 0.0

if discount > 300:
    discount = 300.0

payable = subtotal - discount

print(f"{subtotal:.2f}")
print(f"{discount:.2f}")
print(f"{payable:.2f}")
