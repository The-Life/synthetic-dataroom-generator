# Product Spec: synthetic-dataroom-generator

## Goal

Create deterministic synthetic business datarooms that developers can use to test RAG systems, AI analysts, context graphs, and evidence-grounded workflows.

## Non-goals for v0.1

- No LLM calls
- No real company data
- No web app
- No PDF export
- No multi-tenant SaaS

## v0.1 acceptance criteria

- CLI generates a `northstar-dental` dataroom.
- Output includes Markdown documents, Excel workbooks, and metadata.
- Ground-truth Q&A exists for later eval harnesses.
- At least one intentional contradiction exists.
- Tests verify generated files and metadata.
- GitHub Actions runs the test suite.

## Target users

- AI engineers building RAG systems
- Consultants demonstrating diligence AI workflows
- Enterprise AI teams testing citation/evidence behavior
- Developers building context-graph tooling
