
import schedule
import time

def job():
    with open("practice.py","w") as file:
        file.write("some one has registered to our website")
schedule.every(1).minute.do(job)
print("data entered into the file")
while True:
    schedule.run_all()
    time.sleep(1)