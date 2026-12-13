class college:
    def __enter__(self):
        print("before taking admission into college must visit the college")
        return self

    def student(self):
        print("iam taking admission into a college")

    def __exit__(self, exc_type, exc_value, traceback):
        print("after taking admission we have to pay fees")


with college() as co:
    co.student()