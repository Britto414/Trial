import json
import logging
from datetime import date, datetime
from pathlib import Path
from gradebook import parse_line, grade

logging.basicConfig(level=logging.INFO)
data = Path("data")
data.mkdir(exist_ok=True)
scores = "alice:92\nbob:55\ncara:78"
(data / "scores.txt").write_text(scores)
lines = (data / "scores.txt").read_text().splitlines()
records = [parse_line(line) for line in lines]
result = [{"name": n, "score": s, "grade": grade(s)} for n, s in records]
payload = {"date": datetime.now().isoformat(), "records": result}
(data / "results.json").write_text(json.dumps(payload, indent=2))
saved = json.loads((data / "results.json").read_text())
logging.info("Saved %d records", len(saved["records"]))
deadline = date(2027, 1, 15)
print("Days left:", (deadline - date.today()).days)
