from datetime import datetime, timedelta

print("Welcome to SleepSmart App")

wake_time = input("Enter your wake-up time (HH:MM in 24-hour format): ")

wake_time_obj = datetime.strptime(wake_time, "%H:%M")

print("\nBest times to go to sleep:")

for cycles in [5, 6]:
    sleep_time = wake_time_obj - timedelta(minutes=90 * cycles)
    print(f"- {sleep_time.strftime('%I:%M %p')}  ({cycles} sleep cycles)")
