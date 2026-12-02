class Thermometer:
    def __init__(self, celsius: float = 0.0) -> None:
        self.celsius = celsius  

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError('below absolute zero')
        self._celsius = value

    @celsius.deleter  
    def celsius(self) -> None:
        self._celsius = 0.0
        print('reading cleared')

    @property
    def fahrenheit(self) -> float:  
        return round(self._celsius * 9 / 5 + 32, 1)

    @classmethod
    def from_fahrenheit(cls, value: float) -> 'Thermometer':
        return cls((value - 32) * 5 / 9)

    @staticmethod
    def is_freezing(celsius: float) -> bool:
        return celsius <= 0

    def __repr__(self) -> str:
        return f'Thermometer({self._celsius})'


class LabThermometer(Thermometer):
    def __repr__(self) -> str:
        return f'LabThermometer({self._celsius})'


# ---- Task 1 ----
t = Thermometer(37)
print(t.fahrenheit)  
try:
    t.celsius = -300
except ValueError as e:
    print('ValueError:', e) 
try:
    t.fahrenheit = 100
except AttributeError as e:
    print('AttributeError:', e)  


def caller(th) -> float:  
    th.celsius = th.celsius + 1
    return th.celsius


print(caller(t))  

# ---- Task 2 ----
print(Thermometer.is_freezing(-5), t.is_freezing(20)) 
lab = LabThermometer.from_fahrenheit(212)
print(type(lab), lab) 
del t.celsius 
print(t.celsius)  

