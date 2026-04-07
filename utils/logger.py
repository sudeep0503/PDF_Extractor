import datetime

def log(level, message):
    print(f"[{datetime.datetime.now()}] [{level}] {message}")