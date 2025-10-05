# Dummy natural language parser
def parse(text: str):
    # Example: "Meeting tomorrow at 5pm"
    if "meeting" in text.lower():
        return {"title": "Meeting", "date": "2025-09-27", "time": "17:00"}
    return None
