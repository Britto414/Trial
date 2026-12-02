class BankAccount:
    interest_rate = 0.03  
    total_accounts = 0  

    def __init__(self, owner: str, balance: float) -> None:
        self.owner = owner
        self.balance = balance
        BankAccount.total_accounts += 1


# ---- Task 1 ----
a = BankAccount('Alice', 1000)
b = BankAccount('Bob', 2000)

BankAccount.interest_rate = 0.04 
print(a.interest_rate, b.interest_rate) 

a.interest_rate = 0.05 
print(a.interest_rate, b.interest_rate) 
print(a.__dict__) 

print(BankAccount.total_accounts)  # 2


# ---- Task 2 ----
class Playlist:
    songs = []  


p1, p2 = Playlist(), Playlist()
p1.songs.append('Song A')
print(p2.songs)  


class Playlist: 
    def __init__(self) -> None:
        self.songs = []  

p1, p2 = Playlist(), Playlist()
p1.songs.append('Song A')
print(p1.songs, p2.songs)  

