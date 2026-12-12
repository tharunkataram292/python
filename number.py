def numbers():
    number=1
    while True:
        yield f"{number}"
        number+=1
num=numbers()
for i in range(10):
    print(next(num))