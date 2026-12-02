def set_percentage(value):
    if value < 0 or value > 100:
        raise ValueError("Percentage must be 0 to 100")
    return value

def withdraw(balance, amount):
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if amount > balance:
        raise ValueError("Not enough balance")
    return balance - amount

try:
    print("Percentage:", set_percentage(75))
    print("Balance:", withdraw(1000, 300))
    withdraw(1000, 1500)
except ValueError as error:
    print("Error:", error)

print("Program finished")
