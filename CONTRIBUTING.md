# Contributing

Thanks for your interest in contributing.

## Development setup

```bash
git clone <repo-url>
cd <repo>
python3 -m pip install -e ".[dev]"
pytest -q
ruff check .
```

## Contribution guidelines

- Keep examples fictional. Do not add real client, company, patient, employee, or contract data.
- Prefer deterministic behavior for benchmark fixtures.
- Add tests for new behavior.
- Keep dependencies lightweight.
- Update documentation when changing user-facing commands or file formats.

## Pull request checklist

- [ ] Tests pass with `pytest -q`
- [ ] Lint passes with `ruff check .`
- [ ] README/docs updated if needed
- [ ] No private/proprietary data included
- [ ] Generated files are either ignored or intentionally documented
