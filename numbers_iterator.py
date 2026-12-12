class Number:
    def __init__(self):
        self.number = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.number <= 10:
            limit = self.number
            self.number += 1
            return limit
        raise StopIteration

a = Number()
print(list(a))