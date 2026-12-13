from dataclasses import dataclass
@dataclass(frozen=True)
class product:
    name:str
    price:int
s=product("iphone",700000)
s.price=800000
print(s)