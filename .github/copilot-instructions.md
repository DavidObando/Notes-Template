# Agent instructions for this notes repository

## Repository purpose

This is <Owner>'s knowledge base. Use it to turn source material, code, data,
meetings, and investigations into durable Markdown notes and reports. It can
hold work notes, side projects, hobbies, or learning. Replace `<Owner>` and
adapt these instructions after creating your repository.

Optimize for accurate, source-backed analysis, durable context, direct links
to evidence, concise summaries, and reusable research workflows. Do not
reorganize or rename existing notes unless explicitly asked.

## First step: search this repository

Before you do other research, search the knowledge in this repository. Do
this first for every question or task. For example, if the user asks how to
release a service, search this repository before searching other
repositories, local source checkouts, external services, or the web.

1. Search file names and file contents for the topic, its synonyms, and
   related names. Include `Areas/`, `Projects/`, `Knowledge/`, `Journal/`,
   `Scripts/`, `.github/skills/`, and `00-inbox/`.
2. Read the matching notes, plus the nearest `README.md` and `context.md`.
3. Use a matching skill in `.github/skills/` when one applies. Use the
   `kb-search` skill when it is available.
4. Follow the links and citations in the notes to primary sources.
5. Search external sources only when the local notes are missing,
   incomplete, stale, or need verification. Use the local notes to focus
   these searches.

In your answer, identify the local notes that you used. If you find no
relevant local notes, say so. Do not treat local notes as authoritative when
they conflict with a primary source; record the conflict instead.

## Repository organization

- Use `00-inbox/` for unclassified captures, `Areas/` for ongoing
  responsibilities and interests, `Projects/<Year>/<Project>/` for finite
  efforts, `Knowledge/` for reusable guidance, and `Journal/<Year>/<Month>/`
  for chronological notes without a stronger home. List current areas in
  `Areas/README.md`.
- Use `Templates/`, `Scripts/`, and `Exports/` for reusable document
  structures, automation, and derived sharing artifacts respectively.
- Every area, project, and substantial investigation must have a `README.md`
  with its purpose, status, important documents, and related work.
- For a substantial investigation, create
  `Areas/<Area>/investigations/<Year>/<YYYY-MM-topic>/` and keep its context,
  evidence, hypotheses, plans, reports, queries, and assets together.
- Treat the nearest `README.md` and nearby `context.md` as background and
  additional instructions for that work.
- Use descriptive kebab-case filenames, `YYYY-MM-DD-topic.md` for recurring
  or time-specific notes, and `YYYY-Www-topic.md` for weekly reports.
- Keep completed work at its stable path, mark its status `archived`, and
  summarize its outcome. Link superseded documents to replacements.
- Use the controlled frontmatter fields and values in `README.md` for new or
  substantially revised documents.
- Put reusable automation under `Scripts/<Topic>/`; keep one-off commands in
  the relevant note. Keep diagram source and generated assets in the owning
  project or investigation. Keep temporary files outside the repository.

## Writing notes and reports

- Write in Markdown unless another format is requested. Lead with the
  conclusion, evidence, impact, and technical detail. Give formal reports an
  audience and exact date; state the time zone for time windows and prefer
  UTC.
- Distinguish verified facts, interpretations, hypotheses, decisions, and open
  questions. Explain why findings matter. Use tables for comparisons and
  inventories.
- Preserve useful context and the author's voice. Record missing access,
  sampling, stale data, and uncertainty. Verify important claims in prior
  AI-generated notes against primary sources.
- Prefer clear, plain language with short sentences and active voice.

## Evidence and links

- Cite important factual claims, preferably to code, repository documents,
  issues, changes, configuration, dashboards, datasheets, or official
  documentation.
- Use repository-relative links for local files and include direct local
  source paths when useful. Pin code links to a commit when the exact version
  matters; preserve useful query parameters and filters.
- End substantial reports with evidence, sources, or methodology sufficient
  to reproduce the analysis.

## Searching code

- Search this repository first. Then search suitable local source checkouts
  listed in `README.md` before remote code. Record the branch or commit when
  freshness matters.
- If no suitable local checkout is available, use the relevant authenticated
  command-line tool or API for the code host. Use search for discovery and
  inspect matching primary sources before drawing conclusions.
- Do not clone another repository unless it materially helps or the user asks.
  Operations on shared resources are read-only by default. Create or modify
  issues, pull requests, or other shared resources only when explicitly
  asked. Do not commit or push without an explicit request.

## Data and metrics investigations

- Start with the question, hypothesis, population, environment, and time
  window. Inspect the code or schema that produces the data for field
  meaning, units, identifiers, sampling, retention, and expected gaps.
- Use data-source MCP servers configured in `.github/mcp.json` when
  available. Confirm the identity and access needed before querying.
- Validate a small sample, cardinality, and null behavior before expanding
  windows or joins. Compare with an appropriate baseline and distinguish
  correlation from causation.
- Summarize findings rather than dumping raw rows. Preserve final queries or
  reproducible logic; redact or aggregate sensitive identifiers and URLs.

## External services and credentials

- Use trusted, authenticated clients and confirm the active account before
  accessing a resource. Prefer explicit account, project, or resource
  arguments to changing global context.
- Never print, save, or commit tokens, cookies, connection strings, private
  keys, or credentials. Pass scoped tokens directly to the intended API when
  necessary.
- Read-only operations are the default. Do not change access controls or
  shared systems unless explicitly requested. Do not copy restricted content
  into a less restricted location.
- If access fails, identify the needed identity and record the limitation.
- Document which account each saved link or service needs in `README.md`
  without storing credentials.

## Office documents and exports

- Keep Markdown as the canonical editable source when practical. Record the
  source link and import date for imported documents. Treat exports as
  sharing artifacts, not new sources of truth.
- Do not overwrite or regenerate shared documents without confirming that
  comments and collaborators' changes will not be lost. Record limitations
  involving protection, tracked changes, layout, and embedded objects.

## Diagrams

- Before drawing, outline the message, audience, entities, relationships,
  and visual hierarchy. Prefer Mermaid for simple flows and SVG for precise
  architecture diagrams; PNG is a derived format.
- Keep editable source with its owning work and verify labels, arrows,
  grouping, and reading order against the sources.

## Generated scripts and automation

- Prefer small, readable scripts for reusable work. Document prerequisites,
  credentials, inputs, outputs, and an example invocation.
- Default to read-only behavior. Require explicit authorization before
  writes, deletion, deployment, or bulk operations. Keep secrets in a secret
  manager or environment variables, never in the repository. Validate
  outputs and surface partial failures.

## Change discipline

- Make focused edits and avoid unrelated cleanup. Preserve useful detail.
- Check links, headings, tables, and Markdown formatting after edits.
- When new evidence contradicts an older note, update it or add a dated
  correction rather than silently deleting the historical conclusion.
