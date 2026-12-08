# Tests

Run the offline checks from the repository root with Python 3.9 or newer.

```sh
python3 -m unittest discover -s tests -v
python3 .github/scripts/validate_repo.py
```

Unit tests check the exact example reports, the JSON handoff between skills, catalog copies used for portable installation, scoring, verified URL construction, market fallbacks and invalid inputs. The repository validator also runs JSON fixtures against committed Markdown outputs.

Each skill's eval folder lists activation and non-activation prompts and supplies case inputs with exact expected output. The isolated Claude Code runs are recorded in [Job Board Picker runs](job-board-picker/runs.md) and [Multi-Board Search Links runs](multi-board-search-links/runs.md).
