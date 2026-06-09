"""Dataroom filesystem writer."""

from __future__ import annotations

import json
import re
import shutil
from importlib import resources
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

from synthetic_dataroom.excel import write_employee_workbook, write_revenue_workbook
from synthetic_dataroom.models import Customer, DataroomDataset, Vendor


def slugify(value: str) -> str:
    """Return a filesystem-safe lowercase slug."""

    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def _template_environment() -> Environment:
    template_root = resources.files("synthetic_dataroom") / "templates"
    return Environment(
        loader=FileSystemLoader(str(template_root)),
        autoescape=select_autoescape(enabled_extensions=()),
        trim_blocks=True,
        lstrip_blocks=True,
    )


class DataroomWriter:
    """Write a dataset to a dataroom folder."""

    def __init__(self, output_dir: Path, overwrite: bool = False) -> None:
        self.output_dir = output_dir
        self.overwrite = overwrite
        self.env = _template_environment()

    def write(self, dataset: DataroomDataset) -> Path:
        if self.output_dir.exists() and any(self.output_dir.iterdir()):
            if not self.overwrite:
                raise FileExistsError(
                    f"Output directory {self.output_dir} already exists and is not empty. "
                    "Use --overwrite to replace it."
                )
            shutil.rmtree(self.output_dir)

        self.output_dir.mkdir(parents=True, exist_ok=True)

        self._write_template("README.md.j2", "README.md", dataset=dataset)
        self._write_template("company_profile.md.j2", "company_profile.md", dataset=dataset)
        self._write_template("cim.md.j2", "cim.md", dataset=dataset)
        self._write_template("risk_register.md.j2", "risks/risk_register.md", dataset=dataset)
        self._write_template("board_update.md.j2", "board_materials/q1-board-update.md", dataset=dataset)

        for customer in dataset.customers:
            self._write_template(
                "customer_contract.md.j2",
                f"customer_contracts/{slugify(customer.name)}.md",
                dataset=dataset,
                customer=customer,
            )

        for vendor in dataset.vendors:
            self._write_template(
                "vendor_agreement.md.j2",
                f"vendor_agreements/{slugify(vendor.name)}.md",
                dataset=dataset,
                vendor=vendor,
            )

        write_revenue_workbook(dataset, self.output_dir / "revenue_summary.xlsx")
        write_employee_workbook(dataset, self.output_dir / "hr/employee_roster.xlsx")
        self._write_metadata(dataset)
        return self.output_dir

    def _write_template(self, template_name: str, relative_path: str, **context: object) -> None:
        template = self.env.get_template(template_name)
        self._write_text(relative_path, template.render(**context))

    def _write_text(self, relative_path: str, content: str) -> None:
        path = self.output_dir / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.strip() + "\n", encoding="utf-8")

    def _write_json(self, relative_path: str, data: object) -> None:
        path = self.output_dir / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    def _write_yaml(self, relative_path: str, data: object) -> None:
        path = self.output_dir / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")

    def _write_metadata(self, dataset: DataroomDataset) -> None:
        entities = {
            "company": dataset.company.model_dump(),
            "customers": [customer.model_dump() for customer in dataset.customers],
            "vendors": [vendor.model_dump() for vendor in dataset.vendors],
            "employees": [employee.model_dump() for employee in dataset.employees],
            "risks": [risk.model_dump() for risk in dataset.risks],
            "revenue": {
                "2024_total_millions": dataset.revenue_total(2024),
                "2025_total_millions": dataset.revenue_total(2025),
                "growth_pct_2024_to_2025": dataset.revenue_growth_pct(2024, 2025),
            },
        }
        self._write_json("metadata/entities.json", entities)
        self._write_json(
            "metadata/contradictions.json",
            [contradiction.model_dump() for contradiction in dataset.contradictions],
        )
        self._write_yaml(
            "metadata/ground_truth_qa.yaml",
            [question.model_dump() for question in dataset.ground_truth_questions],
        )


def customer_contract_path(customer: Customer) -> str:
    return f"customer_contracts/{slugify(customer.name)}.md"


def vendor_agreement_path(vendor: Vendor) -> str:
    return f"vendor_agreements/{slugify(vendor.name)}.md"
