import sqlite3
import csv
from pathlib import Path

folder = Path(__file__).resolve().parent
db = sqlite3.connect(":memory:")

db.execute("CREATE TABLE clinics (clinic_id INTEGER, session TEXT, capacity INTEGER)")
db.execute("CREATE TABLE signups (clinic_id INTEGER, participant_id TEXT, attended INTEGER)")

for table, filename in [("clinics", "clinics.csv"), ("signups", "signups.csv")]:
    with (folder / filename).open(newline="") as file:
        rows = csv.reader(file)
        next(rows)
        db.executemany(f"INSERT INTO {table} VALUES (?, ?, ?)", rows)

report = db.execute((folder / "attendance.sql").read_text())

with (folder / "attendance_report.csv").open("w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([col[0] for col in report.description])
    for session, capacity, registered, attended, unused, rate in report:
        writer.writerow([session, capacity, registered, attended, unused, rate])
        print(f"{session}: {attended}/{capacity} spots used ({registered} registered)")

db.close()
