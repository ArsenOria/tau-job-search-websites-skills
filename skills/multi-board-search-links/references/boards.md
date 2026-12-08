# Verified routes and browse fallbacks

The [local board catalog](boards.json) records the source used for each board. Search route and browse checks were done on December 8, 2026.

| ID | Route currently used |
| --- | --- |
| `linkedin` | `keywords` and `location` on [LinkedIn Jobs search](https://www.linkedin.com/jobs/search/?keywords=Data%20Analyst&location=United%20States). A known country name is used when the city is omitted. |
| `indeed` | `q` and `l` on [Indeed US](https://www.indeed.com/jobs?q=Data%20Analyst&l=Chicago%2C%20IL), [Indeed Canada](https://ca.indeed.com/jobs?q=Data%20Analyst&l=Toronto%2C%20ON) and [Indeed UK](https://uk.indeed.com/jobs?q=Data%20Analyst&l=London). Other markets use Indeed's country directory. |
| `glassdoor` | `sc.keyword` for the role. The [observed search](https://www.glassdoor.com/Job/jobs.htm?sc.keyword=Data%20Analyst&locT=C&locId=2887) confirmed the role only. The script omits the location parameters and you set the city on the site. |
| `dice` | `q` and `location` on [Dice US](https://www.dice.com/jobs?q=Data%20Analyst&location=Chicago%2C%20IL). |
| `wellfound` | Exact verified market page for [Data Analyst in the United States](https://wellfound.com/role/l/data-analyst/united-states). Other searches start on the board's jobs page. |
| `working-nomads` | [Location directory](https://www.workingnomads.com/remote-jobs-by-location). Choose the market and role on the site. |
| `y-combinator` | [Startup jobs](https://www.ycombinator.com/jobs). Choose filters on the page. |
| `usajobs` | `k` for keywords in [USAJOBS search](https://www.usajobs.gov/Search/?k=Data%20Analyst). Set the desired location and review hiring paths. |
| `job-bank` | `searchstring` for role, plus the observed `locationparam=22437` and `locationstring=Toronto, ON` for [Toronto](https://www.jobbank.gc.ca/jobsearch/jobsearch?searchstring=Data%20Analyst&locationparam=22437&locationstring=Toronto%2C%20ON). Set other cities on the board. |
| `reed` | Exact verified [Data Analyst in London](https://www.reed.co.uk/jobs/data-analyst-jobs-in-london) page. Other role or city combinations receive a browse link. |
| `experteer` | [US executive career service](https://us.experteer.com/). Use the search controls on the site. |
| `find-a-job` | [UK public vacancy service](https://www.gov.uk/find-a-job). Open the service and enter filters. |

These are public browser URLs. Sign-in, regional redirects or changes to a board's UI may alter the active fields. Confirm visible filter values after opening a link. The scripts do not set work mode, seniority, date posted, or Easy Apply filters.
