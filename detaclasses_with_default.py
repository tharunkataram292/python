from dataclasses import ,field
@dataclass
class student:
    name:str
    age:int
    city:str  = field(default_factory="hyd")
s=student("tharun",19)
print(s)