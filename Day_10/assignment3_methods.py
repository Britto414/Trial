class ShoppingCart:
    def __init__(self) -> None:
        self.items = []  

    def add(self, name: str, price: float) -> None:
        if price <= 0:  # Stretch
            raise ValueError('price must be positive')
        self.items.append((name, price))

    def remove(self, name: str) -> bool:
        for item in self.items:
            if item[0] == name:
                self.items.remove(item)
                return True
        return False  

    def total(self) -> float:
        return sum(price for _, price in self.items)

    def receipt(self) -> str:
        return f'Items: {len(self.items)} | Total: {self.total():,.2f}'

    # Task 2
    def apply_discount(self, percent: float) -> float:
        
        return self.total() * (1 - percent / 100)

    def is_empty(self) -> bool:
        
        return len(self.items) == 0


def format_currency(amount: float) -> str:
    
    return f'₹{amount:,.2f}'


# ---- Task 1 ----
cart = ShoppingCart()
cart.add('Keyboard', 500)
cart.add('Mouse', 650)
cart.add('Cable', 100)
cart.remove('Cable')
print(cart.receipt())  

# ---- Task 2 ----
print(format_currency(cart.apply_discount(10)))  
print(cart.is_empty())  # False


try:
    cart.add('Free item', 0)
except ValueError as e:
    print(e)
print(cart.remove('Laptop'))  

