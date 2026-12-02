import math


class Thermostat:
    def __init__(self) -> None:
        self._target = 20.0  
        self.__history = []  

    def set_target(self, celsius: float) -> None:
        if not 5 <= celsius <= 30:
            raise ValueError(f'target must be 5-30, got {celsius}')
        self._target = celsius
        self.__history.append(celsius)

    def status(self) -> str:
        return f'Target: {self._target}°C ({len(self.__history)} changes recorded)'


# ---- Task 1 ----
t = Thermostat()
t.set_target(18)
t.set_target(20)
t.set_target(22.5)
print(t.status())  

try:
    t.__history
except AttributeError as e:
    print(e)
print([n for n in dir(t) if 'history' in n])  


# ---- Task 2 ----
class Circle:
    def __init__(self, radius: float) -> None:
        if radius <= 0:
            raise ValueError('radius must be > 0')
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def describe(self) -> str:
        return f'Circle r={self.radius}, area={self.area():.2f}'


class Rectangle:
    def __init__(self, w: float, h: float) -> None:
        if w <= 0 or h <= 0:
            raise ValueError('w and h must be > 0')
        self.w, self.h = w, h

    def area(self) -> float:
        return self.w * self.h

    def describe(self) -> str:
        return f'Rectangle {self.w}x{self.h}, area={self.area():.2f}'


class Triangle:
    def __init__(self, base: float, height: float) -> None:
        if base <= 0 or height <= 0:
            raise ValueError('base and height must be > 0')
        self.base, self.height = base, height

    def area(self) -> float:
        return 0.5 * self.base * self.height

    def describe(self) -> str:
        return f'Triangle b={self.base}, h={self.height}, area={self.area():.2f}'


class Square: 
    def __init__(self, side: float) -> None:
        if side <= 0:
            raise ValueError('side must be > 0')
        self.side = side

    def area(self) -> float:
        return self.side ** 2

    def describe(self) -> str:
        return f'Square side={self.side}, area={self.area():.2f}'


def total_area(shapes: list) -> float:
    return round(sum(s.area() for s in shapes), 2)


shapes = [Circle(2), Rectangle(3, 4), Triangle(6, 2)]
for s in shapes:
    print(s.describe())
print(total_area(shapes)) 

print(total_area(shapes + [Square(3)]))  

