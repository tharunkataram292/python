from dataclasses import dataclass
@dataclass
class student:
    name:str
    id:int
    marks:int
s1=student("tharun",1001,35)
print(s1)