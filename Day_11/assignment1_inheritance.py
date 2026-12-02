class Vehicle:
    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    def describe(self) -> str:
        return f'{self.make} {self.model}'

    def __repr__(self) -> str:
        return f'Vehicle({self.make!r}, {self.model!r})'


class TagMixin:  
    def add_tag(self, tag: str) -> None:
        self.__dict__.setdefault('_tags', []).append(tag)

    def tags(self) -> list[str]:
        return self.__dict__.get('_tags', [])

    def __repr__(self) -> str:
        return f'TagMixin(tags={self.tags()})'


class ElectricVehicle(TagMixin, Vehicle): 
    def __init__(self, make: str, model: str, battery_kwh: int) -> None:
        super().__init__(make, model) 
        self.battery_kwh = battery_kwh

    def describe(self) -> str:
        return f'{super().describe()} | {self.battery_kwh} kWh battery'

    def __repr__(self) -> str:
        return f'ElectricVehicle({self.make!r}, {self.model!r}, {self.battery_kwh})'


class ElectricScooter(ElectricVehicle):
    def __init__(self, make: str, model: str, battery_kwh: int, max_speed: int) -> None:
        super().__init__(make, model, battery_kwh)
        self.max_speed = max_speed

    def describe(self) -> str:
        return f'{super().describe()} | max {self.max_speed} km/h'

    def __repr__(self) -> str:
        return f'ElectricScooter({self.make!r}, {self.model!r}, {self.battery_kwh}, {self.max_speed})'


# ---- Task 1 ----
s = ElectricScooter('Ather', '450X', 3, 90)
print(s.describe())  
print(isinstance(s, ElectricScooter), isinstance(s, ElectricVehicle), isinstance(s, Vehicle))
print(ElectricScooter.__mro__)

# ---- Task 2 ----
ev = ElectricVehicle('Tesla', 'Model 3', 60)
ev.add_tag('fast')
ev.add_tag('new')
print(ev.tags()) 
print(hasattr(Vehicle('Toyota', 'Camry'), 'add_tag'))  # False
print(ElectricVehicle.__mro__)
