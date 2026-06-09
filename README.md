# synthetic-dataroom-generator

Generate realistic, deterministic synthetic business datarooms for testing RAG systems, AI analysts, diligence workflows, and context-graph tooling.

The first preset, **Northstar Dental Group**, creates a fictional private-equity-style dataroom with Markdown documents, Excel workbooks, structured metadata, intentional contradictions, and ground-truth Q&A.

## Why this exists

Teams building enterprise AI systems need realistic private-document datasets, but real datarooms cannot be shared. This project creates safe, synthetic corpora that are useful for:

- RAG evaluation
- AI analyst benchmarking
- citation and evidence testing
- entity extraction
- context graph development
- diligence workflow demos

## Quick start

```bash
pip install -e ".[dev]"
synthetic-dataroom generate --preset northstar-dental --output ./sample-dataroom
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

## Example

```bash
synthetic-dataroom generate --preset northstar-dental --output ./tmp/northstar --overwrite
```

## Current preset

### `northstar-dental`

A fictional dental-services platform with multi-location operations, payor concentration, vendor dependencies, staffing risks, and a deliberate revenue-growth contradiction between the CIM and the revenue workbook.

## Roadmap

- Add PDF export
- Add more company presets: insurance brokerage, vertical SaaS, logistics, healthcare services
- Add configurable complexity levels
- Add optional LLM-assisted document variation
- Pair with `context-rag-evals` for evidence-grounded AI analyst evaluation

## Development

```bash
pip install -e ".[dev]"
pytest -q
```

## License

MIT
