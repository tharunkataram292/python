import schedule
import time
def job():
    print("drink water")
schedule.every(1).minute.do(job)
print("its time to drink water")
while True:
    schedule.run_all()
    time.sleep(5)