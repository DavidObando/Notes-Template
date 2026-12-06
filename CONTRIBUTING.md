# Contributing

This guidance applies to changes to the template itself, not to notes created
from it.

1. Keep the starter content generic and suitable for public visibility. Do
   not include personal notes, employer- or vendor-specific configuration,
   production data, or secrets.
2. Preserve search-first behavior, controlled metadata values, and the nine
   document templates unless a change is intentional and documented.
3. Run `python3 Scripts/kb/check-kb.py` and
   `python3 -m unittest discover -s Scripts/kb -p 'test_*.py'`.
4. If you change skills, check discovery with `copilot skill list` (or your
   agent's equivalent) from the repository root.
5. Open a pull request that explains the change and why it helps most users.

Repositories already created from this template are not updated
automatically.
