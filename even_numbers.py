def even_numbers():
    number=2
    while True:
        if number%2==0:
            yield f"{number}"
        number+=1
num=even_numbers()
for i in range(10):
    print(next(num))
