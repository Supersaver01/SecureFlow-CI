from secureflow_ci.engine.orchestrator import Scanner
from secureflow_ci.reports.json_report import render_json

def health(): return {"status": "ok"}
def scan(payload): return render_json(Scanner().scan(payload))
