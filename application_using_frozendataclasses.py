from dataclasses import dataclass
@dataclass(frozen=True)
class application:
    name:str
    age:int
    study:str
    skills:str
n=input("enter your name:")
a=int(input("enter your age:"))
s=input("enter your clalification")
p=input("enter your skills:")
t=application(n,a,s,p)
print(t)
t.skills="python"
print(t)

