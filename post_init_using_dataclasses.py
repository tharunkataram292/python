from dataclasses import dataclass
@dataclass
class Employees:
    name: str
    salary: int
    bonus: int
    total: int = 0
    def __post_init__(self):
        self.total = self.salary + self.bonus
s = Employees("tharun", 50000, 60000)
print(s)
