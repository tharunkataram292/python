from contextlib import contextmanager
@contextmanager
def college():
    print("before going to college")
    try:
        yield
    finally:
        print("going to home")
with college():
    print("after going to college")