def number_plate():
    number=1001
    while True:
        yield f"TS 8 F {number}"
        number+=1
number=number_plate()
for i in range(5):
    print(next(number))