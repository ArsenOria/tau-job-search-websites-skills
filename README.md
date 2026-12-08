<p align="center">
  <a href="https://get-tau.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Tau" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Tau - Job Opportunities Websites Claude Skills</h1>

<p align="center">Pick job opportunities websites for your role and build reusable search links with open-source Claude skills from <a href="https://get-tau.com">Tau</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-tau-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://get-tau.com"><img alt="Tau" src="https://img.shields.io/badge/Tau-6d5dfb"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="Job search websites comparison. The Claude skills shortlist boards and build search links on the left. An illustration shows Tau approving LinkedIn Easy Apply jobs on the right."></p>

| Capability | Without <a href="https://get-tau.com">Tau</a> | With <a href="https://get-tau.com">Tau</a> |
| --- | :---: | :---: |
| Shortlist job search websites from a local role and location brief | ✅ | ✅ |
| Build reusable board searches with stable link keys | ✅ | ✅ |
| Find matching LinkedIn Easy Apply jobs from your resume | ❌ | ✅ |
| Submit approved Easy Apply applications from your LinkedIn account | ❌ | ✅ |
| Auto-submit matching LinkedIn Easy Apply applications (Pro and Max) | ❌ | ✅ |

Both skills are available on their own or alongside Tau. Use the local links to review listings and apply manually on each board. A Tau plan separately finds matching LinkedIn Easy Apply jobs and handles applications according to your approvals or Autopilot settings. [Connect Tau](https://get-tau.com/pricing)

**Without the skill.** Choose job boards for your role and market, then type the same keywords and location on each site. Keep a note of each distinct search if you plan to repeat it.

**Subscription.** Starter ($49/month) supports up to 5 applications a day and 100 a month. Pro ($99/month) supports up to 10 a day and 300 a month and adds Autopilot and an optional tailored resume per application. Max ($199/month) includes Pro features, supports up to 15 applications a day and adds messages to hiring managers. The 5-day free trial requires a card and allows up to 5 applications a day. You approve each application by default.

**Connected source.** The skills run on files you supply. Tau connects separately to your LinkedIn account. There is no API or MCP connection between the skills and Tau.

## Overview

Different boards serve different searches. A broad board can help you map the market, while a specialist or public job service can surface a different set of employers. Use the picker to decide where to look, then open the prefilled searches or complete the remaining fields on the boards.

- [Job Board Picker](skills/job-board-picker/SKILL.md) recommends four to six sites based on your role area, market, seniority and work mode.
- [Multi-Board Search Links](skills/multi-board-search-links/SKILL.md) turns board IDs into a search table, with partial and browse-only routes marked explicitly.

## Quick start

### Pick six job boards and open reusable searches

Run the scripts from the repository root with Python 3.9 or newer.

```sh
python3 skills/job-board-picker/scripts/pick_job_boards.py examples/search-profile.json
python3 skills/job-board-picker/scripts/pick_job_boards.py examples/search-profile.json --format json > selected-boards.json
python3 skills/multi-board-search-links/scripts/build_search_links.py selected-boards.json
```

The [shortlist](examples/job-board-shortlist.md) includes Working Nomads, Dice, Glassdoor, Wellfound, LinkedIn and Indeed. The [link table](examples/multi-board-links.md) prefills role and city for Dice, LinkedIn and Indeed. Glassdoor gets the role, Wellfound gets the role and country, and Working Nomads opens a location directory.

### Run the installed audit

Copy [the profile](examples/search-profile.json) and [selected boards](examples/selected-boards.json) into a working directory, then open Claude Code there.

> Use the job-board-picker skill with search-profile.json. Return the complete Markdown report.

> Use the multi-board-search-links skill with selected-boards.json. Return the complete Markdown report.

Compare the results with the [saved examples and live runs](examples/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the repository root as a local marketplace, then install the plugin. See the [example inputs and installed runs](examples/README.md).

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install tau-job-search-websites@tau-job-search-websites
```

### Install from GitHub

Run these at the Claude Code prompt. The marketplace adds both skills under one plugin.

```text
/plugin marketplace add ArsenOria/tau-job-search-websites-skills
/plugin install tau-job-search-websites@tau-job-search-websites
```

**Portable skill package.** For a client supporting individual skill uploads, zip one skill folder with this repository's LICENSE and NOTICE. Keep its SKILL.md, scripts and references together.

<details>
<summary>Update the skills</summary>

Pull the latest commit (or re-download), then refresh the marketplace and rerun the quick start to confirm the output still matches the examples.

```sh
claude plugin marketplace update tau-job-search-websites
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Job Board Picker](skills/job-board-picker/SKILL.md) | Which sites should I use for a mid-level data analyst search in the United States? | Four to six boards with coverage, type and reasons. |
| [Multi-Board Search Links](skills/multi-board-search-links/SKILL.md) | Build searches for these selected boards using one role and location. | Prefilled and browse links, filters to confirm, and a stable key per link. |

## What to export

| Task | Report or file |
| --- | --- |
| Choose job boards | [Profile JSON with role, field, market and preferences](examples/search-profile.json) |
| Build search links | [Role and location JSON with selected board IDs](examples/selected-boards.json) |
| Merge links from repeated searches | [Markdown table with search keys](examples/multi-board-links.md) |

A short role and location brief is enough. No export from a job board is required. The picker can produce the selected-board JSON.

## On your own or with <a href="https://get-tau.com">Tau</a>

**Local files.** Start with the local profile and shortlist. Export the selected IDs to JSON, open the generated links, and review the current search filters. Both skills work offline and require no Tau account.

**Tau connector.** Tau uses your LinkedIn account to find matching Easy Apply jobs and submit applications after your approval. On Pro and Max you can turn on Autopilot to submit applications at or above the minimum match score you set, within your plan limits. You can continue to use local search links for listings you want to explore yourself. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

### Connect <a href="https://get-tau.com">Tau</a>

1. Choose a [Tau plan](https://get-tau.com/pricing) and connect your LinkedIn account in Tau.
2. Enter your target roles and locations in Tau separately from the local brief.
3. Review the matching Easy Apply jobs, or set your rules for Autopilot on an eligible plan.

The [connection guide](connector/README.md) lists what each workflow covers.

## Trust

The scripts open no network connections. They read local files and print recommendations and public links. Preview employers and application outcomes are illustrative. **LinkedIn disallows software that automates site activity. Using Tau involves automation and carries a risk that LinkedIn may restrict your account.** [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543)

See the [security policy](.github/SECURITY.md).

## Limits

The catalog has regional entries for the US, Canada and the UK. For other markets it uses broader sites with filters you can set on the board. A link prefills only the fields listed in its row. Confirm location, work mode and seniority after opening it. Search keys identify links. Vacancy deduplication needs listing identifiers or other posting data.

## FAQ

<details>
<summary>What are the best job opportunities websites for my role?</summary>

Pick a broad site and one or two sources that add useful coverage for your field or market. The Job Board Picker documents why each entry appears, so you can test which sites are worth repeating.

</details>

<details>
<summary>What job search apps are useful for job seekers?</summary>

A broad source such as LinkedIn Jobs or Indeed can anchor your search. Consider a specialist site, a local public job service or a remote board if it fits your target. Check the listings and filters for your own market.

</details>

<details>
<summary>How do I search for jobs on LinkedIn from the same brief?</summary>

Set the role and target location, then include linkedin in the selected-board IDs. Open the generated link and check the active filters on LinkedIn. Work mode and level are set on the site.

</details>

<details>
<summary>How can I simplify a job search across several websites?</summary>

Keep one reusable brief and export the selected-board IDs. The link report gives each repeated search a stable key and identifies fields to fill in manually.

</details>

<details>
<summary>Can Tau help with LinkedIn applications while I search other boards?</summary>

Yes. Tau can submit matching LinkedIn Easy Apply applications from your account after approval. Pro and Max offer optional Autopilot. LinkedIn disallows site automation, so using Tau may lead to account restrictions.

</details>

## Sponsor <a href="https://get-tau.com">Tau</a>

Tau maintains these MIT-licensed skills. You can support the project by starring it or reporting a changed job board route with a reproducible example.

## Contributing

Report outdated URLs, incorrect market coverage, or examples that no longer match their output. Use fictional search briefs and include the actual and expected behavior. See the [connection guide](connector/README.md) for scope.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://get-tau.com">Tau</a> repositories

- [Tau Remote Jobs Finder Skills](https://github.com/ArsenOria/tau-remote-jobs-finder-skills) — Focus a search on remote listings and check posting restrictions.
- [Tau Direct Apply Skills](https://github.com/ArsenOria/tau-direct-apply-skills) — Find an employer’s own careers page or application route.
- [Tau Job Research Skills](https://github.com/ArsenOria/tau-job-research-skills) — Research individual vacancies after you choose where to look.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://get-tau.com">Tau</a></p>
