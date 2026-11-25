"""Build the offline Digitaltraining 1 receptive keys from the coach guides."""

import argparse
import json
import re

from scripts import build_testdaf_digital_listening as listening
from scripts import build_testdaf_digital_reading as reading


ROOT = reading.ROOT
OUTPUT = ROOT / "assets" / "testdaf-digital-review-keys.js"


def task_sections(text, title_pattern):
    parts = re.split(title_pattern, text, flags=re.MULTILINE)
    if parts[1::2] != list("1234567"):
        raise ValueError("Expected seven task keys in order.")
    return dict(zip(parts[1::2], parts[2::2], strict=True))


def fields(rows, ids, value_index=1, evidence_index=2):
    if [row[0] for row in rows] != ids:
        raise ValueError(f"Unexpected key rows. Expected {ids}.")
    return {"answers": [row[value_index] for row in rows],
            "evidence": {id_: row[evidence_index] for id_, row in zip(ids, rows, strict=True)}}


def reading_keys():
    text = (ROOT / "references" / "testdaf-digital-practice.md").read_text(encoding="utf-8")
    private = text.split("## Private reading key\n", 1)[1].split("## Private writing feedback\n", 1)[0]
    sections = task_sections(private, r"^### D([1-7]) · .+\n")
    result = {}
    for number, count in [(1, 5), (3, 7), (4, 4), (5, 7)]:
        ids = [str(i) for i in range(1, count + 1)]
        result[str(number)] = fields(listening.table_rows(sections[str(number)]), ids)
    order = re.match(r"\s*\*\*Full order ([A-E](?: → [A-E]){4})\.\*\* (.+)", sections["2"])
    if not order or set(order[1].split(" → ")) != set("ABCDE"):
        raise ValueError("Expected all five Lesen D2 segments.")
    result["2"] = {"answers": order[1].split(" → "), "note": order[2].replace("*", "")}
    groups = re.match(
        r"\s*\*\*Sofortversand — (\d+) and (\d+)\. Bündelversand — (\d+) and (\d+)\. "
        r"Unused — (\d+), (\d+), (\d+) and (\d+)\.\*\* (.+)",
        sections["6"],
    )
    if not groups or sorted(groups.groups()[:8]) != list("12345678"):
        raise ValueError("Expected two placements per category and four unused IDs in Lesen D6.")
    destinations = dict(zip(groups.groups()[:8], ["Sofortversand"] * 2 + ["Bündelversand"] * 2 + ["unbenutzt"] * 4,
                            strict=True))
    result["6"] = {"answers": [destinations[id_] for id_ in "12345678"], "note": groups[9]}
    summary = re.match(r"\s*\*\*Select (S\d), (S\d) and (S\d)\.\*\* (.+)", sections["7"])
    if not summary:
        raise ValueError("Expected three Lesen D7 summary errors.")
    result["7"] = {"answers": list(summary.groups()[:3]), "note": summary[4]}
    return result


def listening_keys():
    text = (ROOT / "references" / "academic-listening-keys.md").read_text(encoding="utf-8")
    sections = task_sections(text.split("## P1 —", 1)[0], r"^## D([1-7]) — .+\n")
    result = {}
    for number, count in [(1, 5), (2, 4), (5, 4)]:
        ids = [str(i) for i in range(1, count + 1)]
        result[str(number)] = fields(listening.table_rows(sections[str(number)]), ids)

    summary = re.search(r"\*\*Intended key:\*\* (S\d) and (S\d)\.", sections["3"])
    summary_rows = listening.table_rows(sections["3"])
    if not summary or [row[0] for row in summary_rows] != [f"S{i}" for i in range(1, 6)]:
        raise ValueError("Expected five Hören D3 statements and two target IDs.")
    result["3"] = {"answers": list(summary.groups()), "evidence": dict(summary_rows)}

    labels = {"A": "A", "B": "B", "both": "beide", "neither": "niemand"}
    people = re.findall(r"([1-6])=(both|neither|A|B)\b", sections["4"])
    people_rows = listening.table_rows(sections["4"])
    ids = list("123456")
    if [id_ for id_, _ in people] != ids or [row[0] for row in people_rows] != ids:
        raise ValueError("Expected six Hören D4 classifications.")
    result["4"] = {"answers": [labels[value] for _, value in people], "evidence": dict(people_rows)}

    choices = [row[0].split() + [row[1]] for row in listening.table_rows(sections["6"])]
    result["6"] = fields(choices, list("12345"))
    words = listening.table_rows(sections["7"])
    if len(words) != 4:
        raise ValueError("Expected four Hören D7 discrepancies.")
    result["7"] = {"answers": [row[0] for row in words],
                   "evidence": {id_: f"{forms}. {why}" for id_, forms, why in words}}
    return result


def validate(keys, tasks):
    for task in tasks:
        key = keys[str(task["number"])]
        answers = key["answers"]
        kind = task["kind"]
        if kind in {"summary", "words"}:
            ids = [row[0] for row in task["items"]] if kind == "summary" else re.findall(r"\[(\d+)\]", task["text"])
            if len(set(answers)) != len(answers) or not set(answers) <= set(ids):
                raise ValueError("A selection key contains duplicate or unknown IDs.")
        else:
            if len(answers) != len(task["items"]):
                raise ValueError("Key and task have different numbers of items.")
            if kind == "multiple" and any(value not in {option[0] for option in item[1:]}
                                          for item, value in zip(task["items"], answers, strict=True)):
                raise ValueError("The key refers to an unknown choice.")
            if kind == "functions" and not set(answers) <= {row[0] for row in task["table"][1:]}:
                raise ValueError("The key refers to an unknown function.")


def render():
    keys = {"Lesen": reading_keys(), "Hören": listening_keys()}
    validate(keys["Lesen"], reading.tasks())
    validate(keys["Hören"], listening.tasks())
    return ("// Generated by scripts/build_testdaf_digital_review.py.\n"
            f"window.DIGITAL_RECEPTIVE_KEYS = {json.dumps(keys, ensure_ascii=False, indent=2, sort_keys=True)};\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != result:
            parser.exit(1, "Run python -m scripts.build_testdaf_digital_review to update the review keys.\n")
    else:
        OUTPUT.write_text(result, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
