from datetime import datetime
with open(r"demo.txt", "a") as f:
    timestamp = datetime.now()
    f.write(f"log created on {timestamp}\n")
    print("Log entry added to demo.txt")

def add_logs():
    events = [
        "User logged in",
        "User Viewed login page",
        "User logged out",
        "system backup completed",
    ]
    with open(r"demo.txt", "a") as file:
        for events in events:
            timestamp = datetime.now()
            file.write(f"{timestamp}: {events}\n")
            print(f"Log entry added: {events}")
print("2.five log entries added to demo.txt")

add_logs()