import schedule
import time
def job(name):
    print(f"hello {name}")
schedule.every(1).minute.do(job,"tharun")
while True:
    schedule.run_all()
    time.sleep(60)
    
