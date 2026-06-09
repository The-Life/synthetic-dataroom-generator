# Getting Started

## Install locally

```bash
pip install -e ".[dev]"
```

## Generate the sample dataroom

```bash
synthetic-dataroom generate --preset northstar-dental --output ./sample-dataroom
```

## Regenerate an existing output directory

```bash
synthetic-dataroom generate --preset northstar-dental --output ./sample-dataroom --overwrite
```

## Run tests

```bash
pytest -q
```
