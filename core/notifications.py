import time
from datetime import datetime
from plyer import notification
from core.events import get_all

def check_reminders():
    while True:
        events = get_all()
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        for e in events:
            event_time = f"{e.date} {e.time}"
            if now == str(event_time):
                notification.notify(
                    title="Reminder",
                    message=f"Event: {e.title}",
                    timeout=10
                )
        time.sleep(60)
