# synthetic-dataroom-generator

[![CI](https://github.com/The-Life/synthetic-dataroom-generator/actions/workflows/ci.yml/badge.svg)](https://github.com/The-Life/synthetic-dataroom-generator/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Generate realistic, deterministic synthetic business datarooms for testing RAG systems, AI analysts, diligence workflows, and context-graph tooling.

The first preset, **Northstar Dental Group**, creates a fictional private-equity-style dataroom with Markdown documents, Excel workbooks, structured metadata, intentional contradictions, and ground-truth Q&A.

## Why this exists

Teams building enterprise AI systems need realistic private-document datasets, but real datarooms cannot be shared. This project creates safe, synthetic corpora for:

- RAG evaluation
- AI analyst benchmarking
- citation and evidence testing
- entity extraction
- context graph development
- diligence workflow demos
- synthetic benchmark generation

## Installation

### From source

```bash
git clone https://github.com/The-Life/synthetic-dataroom-generator.git
cd synthetic-dataroom-generator
python3 -m pip install -e ".[dev]"
```

### Runtime-only local install

```bash
python3 -m pip install -e .
```

PyPI packaging can be added after the first public release.

## Quick start

```bash
synthetic-dataroom generate --preset northstar-dental --output ./sample-dataroom
```

Regenerate an existing output directory:

```bash
synthetic-dataroom generate --preset northstar-dental --output ./sample-dataroom --overwrite
```

Generated structure:

```text
sample-dataroom/
  README.md
  company_profile.md
  cim.md
  revenue_summary.xlsx
  customer_contracts/
  vendor_agreements/
  board_materials/
  hr/
  risks/
  metadata/
    entities.json
    contradictions.json
    ground_truth_qa.yaml
```

## Current preset

### `northstar-dental`

A fictional dental-services platform with multi-location operations, payor concentration, vendor dependencies, staffing risks, and a deliberate revenue-growth contradiction between the CIM and the revenue workbook.

The benchmark contradiction:

- `cim.md` claims **18.0% year-over-year revenue growth**.
- `revenue_summary.xlsx` shows 2024 revenue of **$22.2M** and 2025 revenue of **$24.8M**, or **11.7% growth**.

This makes the dataset useful for testing whether AI systems can reconcile conflicting evidence.

## CLI

```bash
synthetic-dataroom --help
synthetic-dataroom generate --help
```

## Using with context-rag-evals

After generating a dataroom, use the included ground-truth questions with [`context-rag-evals`](https://github.com/The-Life/context-rag-evals):

```bash
context-rag-evals template \
  --questions ./sample-dataroom/metadata/ground_truth_qa.yaml \
  --output answers_template.yaml
```

## Development

```bash
python3 -m pip install -e ".[dev]"
pytest -q
ruff check .
```

## Project status

Pre-1.0 / alpha. The current focus is deterministic synthetic dataroom generation for benchmark and demo use cases.

## Roadmap

- Add PDF export
- Add more company presets: insurance brokerage, vertical SaaS, logistics, healthcare services
- Add configurable complexity levels
- Add optional LLM-assisted document variation
- Add richer ground-truth metadata for entity and relationship extraction
- Pair with `context-rag-evals` for evidence-grounded AI analyst evaluation

## Data safety

All included data is fictional. Do not contribute real client, patient, employee, contract, financial, or diligence data.

## License

MIT. See [LICENSE](LICENSE).
