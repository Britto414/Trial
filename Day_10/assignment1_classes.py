class Book:
    def __init__(self, title: str, author: str, pages: int) -> None:
        self.title = title
        self.author = author
        self.pages = pages

    def describe(self) -> str:
        return f'{self.title} by {self.author} ({self.pages} pages)'

    def page_time(self, wpm: int = 250) -> float:  # Stretch
        return self.pages * 300 / wpm / 60  # hours


# ---- Task 1 ----
b1 = Book('Fluent Python', 'Ramalho', 792)
b2 = Book('Clean Code', 'Martin', 464)
b3 = Book('Python Crash Course', 'Matthes', 544)
for b in (b1, b2, b3):
    print(b.__dict__)

b1.pages = 800 
print(b1.pages, b2.pages, b3.pages) 

print(b1.describe())
print(Book.describe(b1))


# ---- Task 2 ----
class Broken:
    def hello():  
        return 'hi'


try:
    Broken().hello()
except TypeError as e:
    print(e)



class Fixed:
    def hello(self) -> str:
        return 'hi'


print(Fixed().hello())


print(round(b1.page_time(), 2))


