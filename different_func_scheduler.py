import schedule
import time

def job():
    print("its time to go to office")
def habbit():
    print("drinking plenty of water is goof for health")
schedule.every().day.at("12:42").do(job)
schedule.every(30).minutes.do(habbit)
while True:
    schedule.run_pending()
    time.sleep(2)