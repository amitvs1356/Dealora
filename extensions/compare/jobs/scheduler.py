import os, time
from apscheduler.schedulers.background import BackgroundScheduler
from .refresher import refresh_query

HOT_QUERIES = ["iPhone 15", "Samsung Galaxy S24", "AirPods Pro", "PS5 Controller"]

def job():
    for q in HOT_QUERIES:
        try:
            refresh_query(q)
        except Exception as e:
            print("refresh error", q, e)

def run_forever():
    sch = BackgroundScheduler()
    sch.add_job(job, "interval", minutes=10, next_run_time=None)
    sch.start()
    print("compare scheduler started; refreshing every 10 min")
    try:
        while True: time.sleep(3600)
    except KeyboardInterrupt:
        sch.shutdown()
