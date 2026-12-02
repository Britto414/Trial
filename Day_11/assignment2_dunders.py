from functools import total_ordering


@total_ordering
class Money:
    def __init__(self, amount: float, currency: str = 'INR') -> None:
        self.amount = amount
        self.currency = currency

    def __repr__(self) -> str:
        return f'Money({self.amount}, {self.currency!r})'

    def __str__(self) -> str:
        symbol = '₹' if self.currency == 'INR' else self.currency + ' '
        return f'{symbol}{self.amount:.2f}'

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Money):
            return NotImplemented
        return (self.amount, self.currency) == (other.amount, other.currency)

    def __lt__(self, other: 'Money') -> bool:
        if self.currency != other.currency:
            raise ValueError('cannot compare different currencies')
        return self.amount < other.amount

    def __add__(self, other: 'Money') -> 'Money':  # Stretch
        if self.currency != other.currency:
            raise ValueError('cannot add different currencies')
        return Money(float(self.amount + other.amount), self.currency)


class Wallet:
    def __init__(self) -> None:
        self._notes: list[Money] = []

    def add(self, m: Money) -> None:
        self._notes.append(m)

    def __len__(self) -> int:
        return len(self._notes)

    def __contains__(self, currency: str) -> bool:
        return any(m.currency == currency for m in self._notes)

    def __call__(self, currency: str) -> float:
        return sum(m.amount for m in self._notes if m.currency == currency)

    def __repr__(self) -> str:
        return f'Wallet({self._notes})'


# ---- Task 1 ----
notes = [Money(250), Money(99.5), Money(1200)]
print(sorted(notes)[0])  
print(repr(sorted(notes)[0])) 
print(max(notes)) 
print(Money(250) == Money(250), Money(250) == 250)  

# ---- Task 2 ----
w = Wallet()
for m in notes:
    w.add(m)
print(len(w), '|', 'INR' in w, '|', 'USD' in w, '|', w('INR')) 
print(Money(100) + Money(50)) 
print(repr(Money(100) + Money(50)))  
