from core.database import SessionLocal, init_db
from core.models import Event
from datetime import datetime, date as dt_date, time as dt_time

init_db()
db = SessionLocal()

def add(title, date_str, time_str):
    # Convert strings to Python objects
    date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()  # string -> date
    time_obj = datetime.strptime(time_str, "%H:%M").time()      # string -> time

    new_event = Event(title=title, date=date_obj, time=time_obj)
    db.add(new_event)
    db.commit()

def get_all():
    return db.query(Event).all()

def delete(event_id):
    event = db.query(Event).filter(Event.id == event_id).first()
    if event:
        db.delete(event)
        db.commit()
