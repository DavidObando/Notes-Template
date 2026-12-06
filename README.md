# Notes

A Markdown knowledge base for durable notes and agent-assisted research. Use
it for work, side projects, hobbies, or learning. Start with
[Getting started](GETTING-STARTED.md).

## Organization system

Organize material by its lifecycle:

| Directory | Purpose |
| --- | --- |
| [00-inbox](00-inbox/) | Unclassified captures awaiting review |
| [Areas](Areas/) | Ongoing responsibilities, systems, and interests |
| [Projects](Projects/) | Finite efforts with a completion condition |
| [Knowledge](Knowledge/) | Guidance reusable across areas and projects |
| [Journal](Journal/) | Chronological notes without a stronger home |
| [Templates](Templates/) | Starter structures for nine document types |
| [Scripts](Scripts/) | Reusable research and reporting automation |
| [Exports](Exports/) | Derived artifacts for sharing |

### Placement

Use the first applicable question:

1. Is this an unresolved capture? Use `00-inbox/`.
2. Does it support an ongoing responsibility? Use `Areas/<Area>/`.
3. Does it have a defined outcome? Use `Projects/<Year>/<Project>/`.
4. Is it reusable across areas or projects? Use `Knowledge/<Topic>/`.
5. Is it primarily chronological? Use `Journal/<Year>/<Month>/`.

Every area, project, and substantial investigation has a `README.md` that
explains its purpose, status, important documents, and related work. Link
important documents from it.

### Investigation packages

Keep related evidence together under
`Areas/<Area>/investigations/<Year>/<YYYY-MM-topic>/`:

```text
README.md          question, conclusion, status, sources, limitations, and map
context.md         optional background
evidence.md        optional observations and sources
hypotheses.md      optional competing explanations
execution-plan.md  optional next steps
queries/           optional reproducible queries
reports/           optional reports
assets/            optional diagrams and related assets
```

### Naming and lifecycle

- Use descriptive kebab-case filenames, `YYYY-MM-DD-topic.md` for event notes,
  and `YYYY-Www-topic.md` for weekly reports.
- Use semantic names for continuously maintained references. Do not rename
  historical files solely to satisfy a newer convention.
- Review the inbox regularly. Keep Markdown, queries, scripts, and diagram
  source canonical; exports are derived copies.
- Keep completed work at its stable path, mark it `archived`, and summarize
  its outcome in its README. Link superseded documents to their replacements.
- Keep temporary downloads outside the repository. Never commit credentials,
  tokens, cookies, connection strings, private keys, or unredacted sensitive
  data.

### Document metadata

For new or substantially revised contexts, investigations, plans, projects,
decisions, reports, meetings, references, and runbooks, use YAML frontmatter:

```yaml
---
title: Investigation title
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: investigation
area: example-area
status: active
---
```

| Field | Controlled values |
| --- | --- |
| `type` | `context`, `investigation`, `project`, `plan`, `decision`, `report`, `meeting`, `reference`, `runbook` |
| `status` | `draft`, `active`, `final`, `superseded`, `archived` |

Add `area`, `project`, `owners`, or tags only when useful. See
[Templates](Templates/) for starters and [validation](Scripts/kb/README.md)
for an offline check.

## Saved links

Add links your work depends on; preserve useful query parameters. For each
link, state the required identity without recording credentials.

| Link | Contents | Required identity |
| --- | --- | --- |
| | | |

## Local source checkouts

List local source checkouts that agents may consult. Verify their branch and
commit before using them as current evidence.

| Local path | Repository | Purpose |
| --- | --- | --- |
| | | |
