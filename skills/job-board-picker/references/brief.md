# Job board picker brief

Use a UTF-8 JSON object with the following fields.

| Field | Values |
| --- | --- |
| `role` | Required role or search phrase, for example `Data Analyst`. |
| `country` | Required two-letter market code such as `US`, `CA`, `GB` or `DE`. `UK` is accepted as `GB`. |
| `location` | Optional city, region or country display name, such as `Chicago, IL`. |
| `field` | Required category. Choose `technology`, `data`, `design`, `marketing`, `operations`, `healthcare`, `education`, `finance`, `public-service` or `other`. |
| `level` | `internship`, `entry`, `mid`, `senior`, `lead`, `executive` or `any` (default). |
| `work_mode` | `remote`, `hybrid`, `onsite` or `any` (default). |

Example:

```json
{
  "role": "Data Analyst",
  "field": "data",
  "country": "US",
  "location": "Chicago, IL",
  "level": "mid",
  "work_mode": "remote"
}
```

The role indicates what you want to search for. The field, country, level and work mode shape board recommendations. No contact details are needed. If the country has no regional board in the catalog, the script returns broader sites with local filters the user can check. The separate `--format json` report is a ready-to-use brief for the companion link skill.
