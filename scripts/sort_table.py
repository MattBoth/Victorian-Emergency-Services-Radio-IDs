import csv
import re
import sys

CSV_PATH, README = "radios.csv", "README.md"
START, END = "<!-- TABLE:START -->", "<!-- TABLE:END -->"

with open(CSV_PATH, newline="", encoding="utf-8") as f:
    rows = [(r[0].strip(), r[1].strip()) for r in csv.reader(f) if len(r) >= 2 and r[0].strip()]

rows = [r for r in rows if r[0].casefold() != "radio name"]
rows = sorted(set(rows), key=lambda r: (r[0].casefold(), r[1]))

with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["Radio Name", "Radio ID"])
    w.writerows(rows)

table = ["| Radio Name | Radio ID |", "| --- | --- |"] + [f"| {n} | {i} |" for n, i in rows]
text = open(README, encoding="utf-8").read()
pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
if not pattern.search(text):
    sys.exit("Table markers not found")
new = pattern.sub(lambda _: START + "\n" + "\n".join(table) + "\n" + END, text)
open(README, "w", encoding="utf-8", newline="\n").write(new)
