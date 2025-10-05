from flask import Blueprint, jsonify, request
from core import events

api = Blueprint("api", __name__)

@api.route("/events", methods=["GET"])
def list_events():
    data = [{"id": e.id, "title": e.title, "date": str(e.date), "time": str(e.time)} for e in events.get_all()]
    return jsonify(data)

@api.route("/events", methods=["POST"])
def add_event():
    data = request.json
    events.add(data["title"], data["date"], data["time"])
    return jsonify({"message": "Event added!"})
