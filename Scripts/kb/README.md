# Knowledge-base checks

`check-kb.py` checks existing YAML frontmatter `type` and `status` values,
relative inline Markdown links, required area/project/investigation README
files, and a small set of common credential patterns. It is read-only and
works offline with Python 3; it does not require credentials or packages.

From the repository root:

```sh
python3 Scripts/kb/check-kb.py
python3 -m unittest discover -s Scripts/kb -p 'test_*.py'
```

For another tree, pass `--root /path/to/notes`. Errors are reported with
paths and line numbers; matching credential values are never printed. A
nonzero exit status means a check failed.

The checker is not a full YAML or Markdown parser. It checks scalar `type`
and `status` fields when present, requires both when frontmatter includes a
`title`, and checks inline links outside fenced code blocks. It does not check
heading fragments, reference-style links, remote URLs, binary files, or
ignored dependency directories. Its credential patterns are not a complete
secret scanner: use a dedicated scanner and a human review before
sharing or publishing content.
