from contextlib import contextmanager
@contextmanager
def watch():
    print("stop watch is starting")
    try:
        yield
    finally:
        print("stop watch stoped time completed")
with watch():
    n=10
    while n>0:
        print(n)
        n-=1
