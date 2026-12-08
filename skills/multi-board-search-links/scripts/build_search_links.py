"""Make verified search URLs or clearly labelled browse links for selected job boards."""

import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import quote, urlencode

CATALOG = Path(__file__).resolve().parents[1] / "references" / "boards.json"
COUNTRIES = {"US": "United States", "CA": "Canada", "GB": "United Kingdom"}
INPUT_KEYS = {"role", "country", "location", "boards"}


def text(value, label, required=True):
    if not isinstance(value, str) or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError(f"{label} must be a single-line string")
    value = value.strip()
    if required and not value:
        raise ValueError(f"{label} must not be empty")
    return value


def read_brief(path, catalog):
    raw = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(raw, dict):
        raise ValueError("brief must be a JSON object")
    if raw.keys() - INPUT_KEYS:
        raise ValueError("unexpected brief field: " + ", ".join(sorted(raw.keys() - INPUT_KEYS)))
    country = text(raw.get("country"), "country").upper()
    if re.fullmatch(r"[A-Z]{2}", country) is None:
        raise ValueError("country must be a two-letter code such as US, CA, GB or DE")
    boards = raw.get("boards")
    if not isinstance(boards, list) or not boards:
        raise ValueError("boards must be a nonempty array of IDs")
    ids = list(dict.fromkeys(text(item, "board ID").casefold() for item in boards))
    unknown = [board_id for board_id in ids if board_id not in catalog]
    if unknown:
        raise ValueError("unknown board ID: " + ", ".join(unknown))
    return {
        "role": text(raw.get("role"), "role"),
        "country": "GB" if country == "UK" else country,
        "location": text(raw.get("location", ""), "location", required=False),
        "boards": ids,
    }


def route(board, brief):
    role, country, city = (brief[key] for key in ("role", "country", "location"))
    browse = board["browse"]
    if board["markets"] and country not in board["markets"]:
        return None, "Outside catalog markets", "Choose another board for this market."

    search = board["search"]
    kind = search["kind"]
    if kind == "query":
        url = search.get("url") or search["urls"].get(country)
        if not url:
            return browse, "Browse", "Choose a country site, then enter role and location."
        fields = {search["role"]: role}
        location = city or (COUNTRIES.get(country) if search.get("country_fallback") else "")
        location_options = search.get("location_options", {}).get(city.casefold())
        if location_options:
            fields.update(location_options)
            label = "Role + location"
            instruction = "Confirm the location field after opening."
        elif location and "location" in search:
            fields[search["location"]] = location
            label = "Role + location" if city else "Role + country"
            instruction = "Confirm the location field after opening."
        else:
            label = "Role only"
            instruction = "Set the location on the board."
        return url + "?" + urlencode(fields, quote_via=quote), label, instruction
    if kind == "role_market_pages":
        url = search["pages"].get(f"{role.casefold()}|{country}")
        if url:
            return url, "Role + country", "Narrow to a city or work setting on the board."
    if kind == "role_city_pages":
        url = search["pages"].get(f"{role.casefold()}|{city.casefold()}")
        if url:
            return url, "Role + location", "Confirm the location and search radius."
    return browse, "Browse", "Enter role and location on the board."


def md(value):
    return escape(value, quote=False).replace("\\", "&#92;").replace("|", "&#124;").replace("`", "&#96;").replace("*", "&#42;").replace("_", "&#95;").replace("[", "&#91;").replace("]", "&#93;")


def render(brief, catalog):
    place = ", ".join(part for part in (brief["location"], brief["country"]) if part)
    lines = [
        "# Multi-board search links", "", f"Role: {md(brief['role'])}  ", f"Target market: {md(place)}",
        "",
        "| Website | Link | Prefilled | Next step | Search key |",
        "| --- | --- | --- | --- | --- |",
    ]
    for board_id in brief["boards"]:
        board = catalog[board_id]
        url, label, instruction = route(board, brief)
        link = f"[Open {board['name']}]({url})" if url else "—"
        key = board_id + ":" + hashlib.sha256(url.encode("utf-8")).hexdigest()[:16] if url else "—"
        lines.append(f"| {board['name']} | {link} | {label} | {instruction} | {key} |")
    lines += ["", "Search keys identify repeated links, not duplicate job postings. Set work mode and level on each board as needed."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path, help="Local UTF-8 JSON brief with selected board IDs")
    args = parser.parse_args()
    try:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        brief = read_brief(args.brief, catalog)
        print(render(brief, catalog))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Error: {error}\n")


if __name__ == "__main__":
    main()
