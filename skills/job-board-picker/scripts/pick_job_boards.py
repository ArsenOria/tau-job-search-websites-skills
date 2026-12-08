"""Shortlist four to six job boards from a local catalog."""

import argparse
import json
from html import escape
from pathlib import Path
import re

CATALOG = Path(__file__).resolve().parents[1] / "references" / "boards.json"
FIELDS = {
    "technology", "data", "design", "marketing", "operations",
    "healthcare", "education", "finance", "public-service", "other",
}
LEVELS = {"internship", "entry", "mid", "senior", "lead", "executive", "any"}
WORK_MODES = {"remote", "hybrid", "onsite", "any"}
INPUT_KEYS = {"role", "country", "location", "field", "level", "work_mode"}


def text(value, label, required=True):
    if not isinstance(value, str) or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError(f"{label} must be a single-line string")
    value = value.strip()
    if required and not value:
        raise ValueError(f"{label} must not be empty")
    return value


def choice(data, key, values, default=None):
    value = text(data.get(key, default), key).casefold()
    if value not in values:
        raise ValueError(f"{key} must be one of {', '.join(sorted(values))}")
    return value


def read_brief(path):
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(raw, dict):
        raise ValueError("brief must be a JSON object")
    if raw.keys() - INPUT_KEYS:
        raise ValueError("unexpected brief field: " + ", ".join(sorted(raw.keys() - INPUT_KEYS)))
    country = text(raw.get("country"), "country").upper()
    if re.fullmatch(r"[A-Z]{2}", country) is None:
        raise ValueError("country must be a two-letter code such as US, CA, GB or DE")
    return {
        "role": text(raw.get("role"), "role"),
        "country": "GB" if country == "UK" else country,
        "location": text(raw.get("location", ""), "location", required=False),
        "field": choice(raw, "field", FIELDS),
        "level": choice(raw, "level", LEVELS, "any"),
        "work_mode": choice(raw, "work_mode", WORK_MODES, "any"),
    }


def rank(brief, catalog):
    scored = []
    for board_id, board in catalog.items():
        local = brief["country"] in board["markets"]
        if board["markets"] and not local:
            continue
        category = board["category"]
        if category == "Remote" and brief["work_mode"] in {"hybrid", "onsite"}:
            continue
        specialist = brief["field"] in board["fields"]
        if category == "Technology" and not specialist:
            continue
        seniority = brief["level"] in board["levels"]
        if category == "Executive" and not seniority:
            continue
        remote = category == "Remote" and brief["work_mode"] == "remote"
        reasons = [board["why"]]
        if local:
            reasons.append(f"covers {brief['country']}")
        if specialist:
            reasons.append(f"{brief['field'].replace('-', ' ')} focus")
        if seniority:
            reasons.append(f"{brief['level']} pathways")
        if remote:
            reasons.append("matches fully remote preference")
        general = category == "General"
        score = 2 * local + 4 * specialist + 3 * seniority + 8 * remote + 3 * general
        scored.append((score, board_id, board, "; ".join(reasons)))
    scored.sort(key=lambda result: -result[0])
    selected = scored[:6]
    if len(selected) > 4 and selected[4][0] == 0:
        selected = selected[:4]
    return selected


def md(value):
    return escape(value, quote=False).replace("\\", "&#92;").replace("|", "&#124;").replace("`", "&#96;").replace("*", "&#42;").replace("_", "&#95;").replace("[", "&#91;").replace("]", "&#93;")


def render(brief, selected):
    place = ", ".join(part for part in (brief["location"], brief["country"]) if part)
    lines = [
        "# Job board shortlist",
        "",
        f"Role: {md(brief['role'])}  ",
        f"Area: {brief['field'].replace('-', ' ')} · Level: {brief['level']} · Work mode: {brief['work_mode']}  ",
        f"Target market: {md(place)}",
        "",
        "| Board ID | Website | Type | Why it is on the shortlist |",
        "| --- | --- | --- | --- |",
    ]
    for _, board_id, board, reason in selected:
        lines.append(f"| {board_id} | [{board['name']}]({board['browse']}) | {board['category']} | {reason}. |")
    lines += ["", "Check listing-level eligibility and work arrangements on each board."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path, help="Local UTF-8 JSON search brief")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown",
                        help="Output Markdown or a search brief with the selected board IDs")
    args = parser.parse_args()
    try:
        brief = read_brief(args.brief)
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        selected = rank(brief, catalog)
        if args.format == "json":
            result = {key: brief[key] for key in ("role", "country", "location")}
            result["boards"] = [board_id for _, board_id, _, _ in selected]
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(render(brief, selected))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
