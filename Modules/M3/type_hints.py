from typing import Any

class City:
    def __init__(self, name ,location):
        self.name: str = name
        self.location: str = location

text: str = "Hello, World!"
percentage: int = 90
pi: float = 3.14159

number: int | float = 42

digits: list[int] = [1, 2, 3, 4, 5]

table_5: tuple[int, ...] = tuple(i * 5 for i in range(1, 5))

paris = City("Paris", "France")
city_temp: tuple[City, float] = (paris, 22.5)

shipment: dict[str, Any] = {
    "id": 12710,
    "weight": 40,
    "content": "wooden furniture",
    "status": "in transit"
}

def root(num: int | float, exp: float | None) -> float:
    return pow(num, 0.5 if exp is None else exp)


root_25 = root(25, None)
print(root_25)