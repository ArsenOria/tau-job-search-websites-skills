# Multi-board search brief

Supply one UTF-8 JSON object.

| Field | Format |
| --- | --- |
| `role` | Required role or search phrase. |
| `country` | Required two-letter market code. `UK` maps to `GB`. |
| `location` | Optional city or region label. Include the country in places with ambiguous names. |
| `boards` | Nonempty list of IDs from the [board catalog](boards.md). Repeated IDs are collapsed in input order. |

Example:

```json
{
  "role": "Data Analyst",
  "country": "US",
  "location": "Chicago, IL",
  "boards": ["linkedin", "indeed", "glassdoor"]
}
```

Each row shows what the link prefills, what to do next, and a stable search key made from the board ID and a SHA-256 prefix of the generated URL. Two briefs may share a key when they lead to the same browse page. The key works for bookmarks and spreadsheets. Vacancy deduplication needs the employer, title, geography or a listing ID.

An unsupported regional board gets a market warning and no fabricated link. An available board without a verified route gets a browse link and manual search instructions. The script does not check job availability or apply board filters beyond those shown.
