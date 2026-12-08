---
name: multi-board-search-links
description: Generate reusable job search links across selected websites such as LinkedIn, Indeed, Glassdoor and specialist boards from one brief.
---

# Multi-board search links

Use this skill when someone already chose the job boards and wants search links from one role and location brief, or wants stable keys for merging repeated links.

1. Read the [brief format](references/brief.md) and [verified URL routes](references/boards.md). Accept a portable selection file from the job board picker or build the same shape from named boards and facts the user gave.
2. Invoke `python3 "${CLAUDE_PLUGIN_ROOT}/skills/multi-board-search-links/scripts/build_search_links.py" <brief.json>` in an installed plugin. For a standalone skill, locate the bundled `scripts/build_search_links.py` next to this file.
3. Return the complete link table. Keep the prefill label and next step for each row so the user knows what to confirm or enter.
4. Keep each search key. Keys identify repeated search URLs, while duplicate postings require their own listing identifiers.

This skill builds links offline. It does not retrieve listings, confirm filter state in a live session, or apply for work.
