"""Generate the offline paper reading and listening data from the candidate sheets."""

import argparse
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
PRACTICE = ASSETS / "testdaf-paper-practice"
OUTPUT = ASSETS / "testdaf-paper-receptive-run" / "tasks.js"


def rows(table):
    return [
        [cell.strip() for cell in line.strip("|").split("|")]
        for line in table.strip().splitlines() if not line.startswith("| ---")
    ]


def paragraphs(text):
    return [
        part.strip().removeprefix("#") if part.strip().startswith("### ") else part.strip()
        for part in text.strip().split("\n\n") if part.strip()
    ]


def seconds(value):
    minutes, secs = map(int, value.split(":"))
    return minutes * 60 + secs


def reading_groups():
    booklet = (PRACTICE / "lesen.md").read_text(encoding="utf-8")
    parts = re.split(r"^## (Aufgabe [123] · .+)\n", booklet, flags=re.MULTILINE)
    groups = []
    for index, (title, body) in enumerate(zip(parts[1::2], parts[2::2], strict=True), start=1):
        if index == 2:
            questions = re.split(r"^\*\*(\d+)\. ([^\n]+)\*\*\s*\n", body, flags=re.MULTILINE)
            items = [
                {"id": number, "text": question, "options": re.findall(r"^- ([A-C] · .+)$", options, re.MULTILINE)}
                for number, question, options in zip(questions[1::3], questions[2::3], questions[3::3], strict=True)
            ]
            if any(len(item["options"]) != 3 for item in items):
                raise ValueError("Expected three options per paper reading question.")
            group = {"title": title, "source": paragraphs(questions[0]), "items": items, "choices": list("ABC")}
        else:
            tables = list(re.finditer(r"(?:^\|[^\n]+\n?)+", body, re.MULTILINE))
            if len(tables) != (2 if index == 1 else 1):
                raise ValueError(f"Unexpected table inventory in paper reading part {index}.")
            group = {
                "title": title, "source": paragraphs(body[:tables[0].start()]),
                "items": [{"id": number, "text": text} for number, text, _ in rows(tables[-1][0])[1:]],
                "choices": list("BCDEFGHI" if index == 1 else "JNL"),
            }
            if index == 1:
                group["table"] = rows(tables[0][0])
        expected = [str(n) for n in range((index - 1) * 10 + 1, index * 10 + 1)]
        if [item["id"] for item in group["items"]] != expected:
            raise ValueError(f"Incorrect paper reading item numbers in part {index}.")
        groups.append(group)
    if len(groups) != 3:
        raise ValueError("Expected three groups in the paper reading booklet.")
    return groups


def listening_tasks(schedule):
    source = (ROOT / "references" / "academic-listening-practice.md").read_text(encoding="utf-8")
    worksheets = dict(re.findall(r"^## (P[123]) — [^\n]+\n([\s\S]*?)(?=^## |\Z)", source, re.MULTILINE))
    listening = schedule.split("## Hörverstehen\n", 1)[1].split("\n## ", 1)[0]
    phase_table = re.findall(r"^\| (P[123]) \| [^|]+ \| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", listening, re.MULTILINE)
    if [number for number, *_ in phase_table] != ["P1", "P2", "P3"]:
        raise ValueError("Expected P1–P3 in the paper listening phase table.")
    tasks = []
    for index, (label, preview, playback, windows) in enumerate(phase_table, start=1):
        table = re.search(r"(?:^\|[^\n]+\n?)+", worksheets[label], re.MULTILINE)
        items = [{"id": row[0], "text": row[1]} for row in rows(table[0])[1:]]
        response = [seconds(value) for value in re.findall(r"\b\d+:\d\d\b", windows)]
        track = re.search(r"\(\.\./([^()]+\.mp3)\)", playback)[1]
        expected = [str(n) for n in range(1, (8, 10, 7)[index - 1] + 1)]
        if ([item["id"] for item in items] != expected or len(response) != (2 if index == 3 else 1)
                or not (ASSETS / track).is_file()):
            raise ValueError(f"Missing paper listening fields, phases or track for {label}.")
        tasks.append({
            "number": index + 2, "kind": "listen", "step": label, "label": f"Hören · {label}",
            "key": f"Hören-{label}", "mediaTitle": label, "preview": seconds(preview.strip()),
            "response": response, "track": track, "items": items, "choices": ["R", "F"] if index == 2 else [],
        })
    return tasks


def tasks():
    schedule = (PRACTICE / "start.md").read_text(encoding="utf-8")
    reading_work, reading_transfer = re.search(r"Arbeiten Sie (\d+) Minuten und übertragen Sie danach in (\d+) Minuten", schedule).groups()
    listening_transfer = re.search(r"Übertragen Sie erst nach P3 in (\d+) Minuten", schedule)[1]
    return [
        {"number": 1, "kind": "read", "step": "Lesen", "label": "Lesen · Bearbeiten", "key": "Lesen-Arbeit",
         "duration": int(reading_work) * 60, "groups": reading_groups()},
        {"number": 2, "kind": "transfer", "step": "Bogen", "label": "Lesen · Übertragen",
         "key": "Lesen-Antwortbogen", "duration": int(reading_transfer) * 60},
        *listening_tasks(schedule),
        {"number": 6, "kind": "transfer", "step": "Bogen", "label": "Hören · Übertragen",
         "key": "Hören-Antwortbogen", "duration": int(listening_transfer) * 60},
    ]


def render():
    body = json.dumps(tasks(), ensure_ascii=False, indent=2)
    return "// Generated by scripts/build_testdaf_paper_receptive.py.\n" + f"window.PAPER_TASKS = {body};\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != result:
            parser.exit(1, "Run scripts/build_testdaf_paper_receptive.py to update the runner data.\n")
    else:
        OUTPUT.write_text(result, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
