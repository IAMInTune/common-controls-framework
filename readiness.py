"""Show readiness by framework from common_controls.csv.

Run: python3 readiness.py
Add a framework name to list its open requirements: python3 readiness.py HIPAA
"""
import csv
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
COLUMNS = {"SOC 2": "SOC2", "ISO 27001": "ISO27001", "GDPR": "GDPR",
           "HIPAA": "HIPAA", "NIST CSF 2.0": "NIST_CSF"}


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split(text):
    return [part.strip() for part in text.split(",") if part.strip()]


def status_for(control, framework):
    """Some gaps affect only certain frameworks, such as a GDPR-only gap."""
    affects = control["GapAffects"]
    if affects in ("", "All") or framework in split(affects):
        return control["Status"]
    return "Implemented"


def result(statuses, extra_work):
    """A requirement is in place only when every active control is done."""
    active = [s for s in statuses if s != "Not applicable"]
    done = active.count("Implemented")
    if not active:
        return "Not applicable"
    if done == len(active) and not extra_work:
        return "In place"
    return "Partly" if done else "Not yet"


def main():
    controls = read("common_controls.csv")
    notes = {}
    for row in read("scope_notes.csv"):
        for req in split(row["Requirements"]):
            notes[(row["Framework"], req)] = row["Effect"]

    wanted = sys.argv[1] if len(sys.argv) > 1 else None
    if wanted and wanted not in COLUMNS:
        sys.exit("Choose one of: " + ", ".join(COLUMNS))

    print("Controls:", dict(Counter(c["Status"] for c in controls)))
    print(f"{'Framework':<14}{'In scope':>9}{'In place':>9}{'Partly':>8}{'Not yet':>9}{'Percent':>9}")
    for name, column in COLUMNS.items():
        found = {}
        for c in controls:
            for req in split(c[column]):
                found.setdefault(req, []).append(c)
        results = {}
        for req, items in found.items():
            note = notes.get((name, req))
            if note != "Out of scope":
                results[req] = result([status_for(c, name) for c in items], note == "Extra work")
        n = Counter(results.values())
        total = len(results) - n["Not applicable"]
        percent = n["In place"] / total if total else 0
        print(f"{name:<14}{total:>9}{n['In place']:>9}{n['Partly']:>8}{n['Not yet']:>9}{percent:>9.0%}")
        if name == wanted:
            for req, r in results.items():
                if r in ("Partly", "Not yet"):
                    ids = [c["ID"] for c in found[req] if status_for(c, name) in ("In progress", "Not started")]
                    print(f"  {req:<24}{r:<9}{', '.join(ids) or 'See scope_notes.csv'}")


if __name__ == "__main__":
    main()
