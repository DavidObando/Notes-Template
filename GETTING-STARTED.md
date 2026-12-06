# Getting started

## Create your knowledge base

1. On the template repository, select **Use this template** and create a
   **private** repository. Notes often contain personal, employer, or
   customer information; keep them private unless you intend to publish
   them. If you take work notes, confirm your employer permits storing that
   content in the chosen host.
2. Clone your new repository and open it. Start your coding agent (for
   example, GitHub Copilot CLI) from its root and trust the folder only after
   reviewing its instructions, skills, and `.github/mcp.json`. Trusted
   configuration can start local programs.
3. Replace `<Owner>` in [.github/copilot-instructions.md](.github/copilot-instructions.md).
   Review the instructions and adapt them to your work or hobby.
4. Rename `Areas/Example-Area/` to your first area and update
   [Areas/README.md](Areas/README.md). Replace its example text and adjust its
   links as needed.
5. Add your saved links and local source checkouts to [README.md](README.md).
   Do not add tokens or other secrets.
6. Optionally add MCP servers (see below). In Copilot CLI, run `/mcp list` and
   `/skills` to inspect configured servers and discovered skills.
7. Capture a note in [00-inbox](00-inbox/), then ask your agent to use the
   `inbox-triage` skill. Review proposed moves before approving them.
8. Run `python3 Scripts/kb/check-kb.py` from the repository root.

## MCP integrations

[.github/mcp.json](.github/mcp.json) starts empty. Add Model Context Protocol
servers for the tools you use, such as an issue tracker, chat, documentation,
monitoring, or a database. Each entry is either a local `stdio` command or a
remote `http` server:

```json
{
  "mcpServers": {
    "example-local": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "example-mcp-server"],
      "tools": ["*"]
    },
    "example-remote": {
      "type": "http",
      "url": "https://mcp.example.com/mcp",
      "tools": ["*"]
    }
  }
}
```

Only add servers from sources you trust. Record each server's prerequisites
(accounts, local tools, access) in the table below so future you knows what
it needs. Do not commit client secrets, cookies, or access tokens; use your
agent's OAuth flow or environment variables instead.

| Server | Prerequisites |
| --- | --- |
| | |

In Copilot CLI, run `/mcp disable <server-name>` for a server you do not need
and `/mcp enable <server-name>` to re-enable it. Availability depends on your
accounts and access; do not assume a server can reach a resource merely
because it is listed.

## Work with agents

Start with the [agent workflow guide](Knowledge/ai-workflows/working-with-agents-in-this-repo.md).
Agents search this repository first, then verify important claims against
primary sources. Review generated notes and any proposed external writes.

The instructions and skills live in `.github/` because GitHub Copilot reads
them there. Other agents can use the same files; point them at
`.github/copilot-instructions.md` or copy it to the file your agent expects
(for example, `AGENTS.md`).

## Keep up with the template

Repositories created from a template do not receive later template changes
automatically. To pick up improvements, compare your repository with the
template and copy the changes you want. To improve the template itself, see
[CONTRIBUTING.md](CONTRIBUTING.md).
