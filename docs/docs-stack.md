# Documentation Stack

## Current tooling

| Package              | Pinned range     | Resolved  | Role                        |
|----------------------|------------------|-----------|-----------------------------|
| mkdocs               | `>=1.6,<2`       | 1.6.1     | Static-site generator       |
| mkdocs-material      | `>=9.6,<10`      | 9.7.6     | Theme (light/dark, search)  |
| mkdocstrings[python] | `>=0.27,<2`      | 1.0.3     | API docs from docstrings    |
| pymdown-extensions   | (transitive)     | 10.21     | Markdown extensions         |

## MkDocs 2.0 situation

MkDocs 2.0 introduces breaking changes that affect this project:

- **Plugin system removed** — our `search` and `mkdocstrings` plugins would stop working.
- **Theme system rewritten** — Material for MkDocs compatibility is broken.
- **Config format switched to TOML** — our `mkdocs.yml` would need rewriting.
- **Licensing unclear** — MkDocs 2.0 was released without a license file.

No migration path from 1.x to 2.0 exists. The Material for MkDocs team has pinned
`mkdocs<2` since version 9.7.5 and is developing
[Zensical](https://zensical.org) as a potential drop-in replacement for MkDocs 1.x.

### What we did

1. **Pinned `mkdocs<2`** in `pyproject.toml` so our own constraints block 2.0
   regardless of what transitive dependencies do.
2. **Suppressed the build warning** by setting `NO_MKDOCS_2_WARNING=1` in
   `.env.example`, `.env.test`, and `scripts/serve_docs.py` — the officially
   recommended approach from the Material for MkDocs team.
3. **Added a docs build smoke test** (`tests/test_docs.py`) that runs
   `mkdocs build --strict` to catch breakage from any dependency change.

### Future actions

- Monitor Zensical progress as a potential MkDocs replacement.
- If MkDocs 1.x stops receiving security fixes, evaluate Sphinx, Zensical,
  or another static-site generator.
- Re-evaluate when Material for MkDocs announces its long-term plan.
