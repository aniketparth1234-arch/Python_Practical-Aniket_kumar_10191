# Name: Aniket Kumar
# ERP: RU-25-10191
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import os
import xml.etree.ElementTree as ET
from xml.dom import minidom

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 60  # keep records with score >= 60

SAMPLE = [
    (1, "Aarav", "CSE", 88, "Pass"), (2, "Diya", "ECE", 72, "Pass"),
    (3, "Kabir", "CSE", 45, "Fail"), (4, "Meera", "ME", 91, "Pass"),
    (5, "Rohan", "ECE", 58, "Fail"), (6, "Sana", "ME", 67, "Pass"),
    (7, "Vikram", "CSE", 79, "Pass"), (8, "Isha", "CE", 83, "Pass"),
    (9, "Nikhil", "CE", 39, "Fail"), (10, "Tanvi", "ECE", 95, "Pass"),
    (11, "Yash", "ME", 62, "Pass"), (12, "Pooja", "CSE", 54, "Fail"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(SAMPLE)


def read_csv():
    with open(CSV_FILE, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def statistics(rows):
    scores = [r["Score"] for r in rows]
    stats = {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "per_branch": {},
    }
    for r in rows:
        b = stats["per_branch"].setdefault(r["Branch"], {"count": 0, "total": 0})
        b["count"] += 1
        b["total"] += r["Score"]
    for b in stats["per_branch"].values():
        b["mean"] = round(b.pop("total") / b["count"], 2)
    return stats


def export_json(rows, stats):
    with open(os.path.join(BASE, "output.json"), "w", encoding="utf-8") as f:
        json.dump({"summary": stats, "students": rows}, f, indent=4)


def export_xml(rows, stats):
    root = ET.Element("report")
    summ = ET.SubElement(root, "summary", count=str(stats["count"]), mean=str(stats["mean"]),
                         min=str(stats["min"]), max=str(stats["max"]))
    for br, d in stats["per_branch"].items():
        ET.SubElement(summ, "branch", name=br, count=str(d["count"]), mean=str(d["mean"]))
    studs = ET.SubElement(root, "students")
    for r in rows:
        s = ET.SubElement(studs, "student", id=str(r["ID"]))
        for k in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, k.lower()).text = str(r[k])
    pretty = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    with open(os.path.join(BASE, "output.xml"), "w", encoding="utf-8") as f:
        f.write(pretty)


def export_html(rows, stats):
    trs = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']}</td><td class='{r['Status'].lower()}'>{r['Status']}</td></tr>"
        for r in rows)
    branch_lines = "".join(f"<li>{b}: {d['count']} students, mean {d['mean']}</li>"
                           for b, d in stats["per_branch"].items())
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; }}
table {{ border-collapse: collapse; width: 70%; }}
th, td {{ border: 1px solid #999; padding: 8px 12px; text-align: left; }}
th {{ background: #2c3e50; color: white; }}
tr:nth-child(even) {{ background: #f2f2f2; }}
.pass {{ color: green; font-weight: bold; }} .fail {{ color: red; font-weight: bold; }}
</style></head><body>
<h2>Student Report (Score &ge; {THRESHOLD})</h2>
<p>Count: {stats['count']} | Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']}</p>
<ul>{branch_lines}</ul>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{trs}
</table></body></html>"""
    with open(os.path.join(BASE, "output.html"), "w", encoding="utf-8") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    print("Overall statistics (all records):")
    print(json.dumps(statistics(rows), indent=2))

    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\nRecords with score >= {THRESHOLD}: {len(filtered)} of {len(rows)}")
    stats = statistics(filtered)

    export_json(filtered, stats)
    export_xml(filtered, stats)
    export_html(filtered, stats)
    print("Created: students.csv, output.json, output.xml, output.html")


if __name__ == "__main__":
    main()
