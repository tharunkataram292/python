class even:
    def __init__(self):
        self.number = 2
    def __iter__(self): 
        return self 
    def __next__(self):
        if self.number <= 20:
            limit = self.number
            self.number += 2
            return limit
        raise StopIteration 
a=even()
print(list(a))