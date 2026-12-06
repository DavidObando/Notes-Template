---
title: Working with agents in this repository
created: 2026-12-02
updated: 2026-12-02
type: reference
status: active
---

# Working with agents in this repository

Search local notes first. They give leads and context, but they can be stale or
AI-generated. Verify important claims against primary sources and record
uncertainty.

## Start or continue an investigation

Ask an agent to search the repository, state the question and scope, and use
the `new-investigation` skill if a substantial investigation needs a home.
For existing work, point to its README and ask the agent to read the nearby
context and evidence before continuing.

## Review the result

Check citations against sources. Separate verified observations from
interpretations, hypotheses, and decisions. Check dates, permissions,
sampling, limitations, and relative links. Review any proposed external
changes before authorizing them.

## Reuse a workflow

Put reusable task instructions in `.github/skills/<name>/SKILL.md` with
`name` and `description` frontmatter. Keep scripts and references beside the
skill. In Copilot CLI, check discovery with `copilot skill list`.

## Use integrations safely

Review [integration prerequisites](../../GETTING-STARTED.md#mcp-integrations).
Use the right identity, prefer read-only access, and never put credentials or
sensitive raw data in notes. Ask for explicit authorization before
changing shared systems.

## Sources

- [Repository organization](../../README.md)
- [Agent instructions](../../.github/copilot-instructions.md)
- [Investigation template](../../Templates/investigation.md)
