import json, os

class CampusAgent:
    def __init__(self):
        kb_path = os.path.join(os.path.dirname(__file__), "..", "data", "kb.json")
        with open(kb_path) as f:
            self.kb = json.load(f)

    def handle_query(self, query: str) -> str:
        q = query.lower()
        if "time" in q or "timetable" in q:
            if "monday" in q:
                return "\n".join(self.kb["timetable"]["monday"])
            elif "friday" in q:
                return "\n".join(self.kb["timetable"]["friday"])
            return "I can show you timetables for days like Monday or Friday."
        if "event" in q:
            return "\n".join([f"{e['name']} on {e['date']}" for e in self.kb["events"]])
        if "contact" in q or "faculty" in q:
            return "\n".join([f"{k}: {v}" for k,v in self.kb["faculty"].items()])
        if "library" in q:
            return self.kb["faq"]["library hours"]
        if "exam" in q:
            return self.kb["faq"]["exam form deadline"]
        return "I couldn't match a FAQ. Try asking in a different way."
