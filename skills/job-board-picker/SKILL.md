---
name: job-board-picker
description: Pick four to six job-search websites for a target role, country, level and work preference from a sourced local job board catalog.
---

# Job board picker

Use this skill when someone asks where to look for vacancies, wants a shortlist of job boards, or wants job-search sites for a specific profession or market.

1. Collect a target role, industry or function, and country. Carry over only the city, level and work mode the user supplied. Use `any` for unspecified preferences.
2. Follow the [input format](references/brief.md). If an existing search brief already matches it, use that file as-is. The [board catalog](references/boards.md) explains market coverage and scoring.
3. Invoke `python3 "${CLAUDE_PLUGIN_ROOT}/skills/job-board-picker/scripts/pick_job_boards.py" <brief.json>` in an installed plugin. For a standalone skill, locate the bundled `scripts/pick_job_boards.py` next to this file.
4. Return the complete recommendation table. The catalog describes where to search, so each actual posting's location and eligibility still need review.
5. For a machine-readable handoff, rerun with `--format json`. This produces the role, country, location and selected board IDs for a multi-board search.

Use this skill for board selection. A specific employer's career page or eligibility for a particular posting needs a different workflow.
