class BankError(Exception):
    pass
class InsufficientFundsError(BankError):
    pass
class InvalidAccountError(BankError):
    pass

def transfer(accounts, account, amount):
    if account not in accounts:
        raise InvalidAccountError("Account not found")
    if amount > accounts[account]:
        raise InsufficientFundsError("Not enough balance")
    accounts[account] -= amount
    print("Transfer successful")

accounts = {"A1": 1000}
try:
    transfer(accounts, "A1", 1500)
except BankError as error:
    print(type(error).__name__, error)
