"""Excel workbook generation utilities."""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

from synthetic_dataroom.models import DataroomDataset

HEADER_FILL = PatternFill("solid", fgColor="1F2937")
HEADER_FONT = Font(color="FFFFFF", bold=True)


def _style_header(ws) -> None:
    for cell in ws[1]:
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT


def _autosize(ws) -> None:
    for column_cells in ws.columns:
        max_length = max(len(str(cell.value or "")) for cell in column_cells)
        ws.column_dimensions[get_column_letter(column_cells[0].column)].width = min(max_length + 2, 42)


def write_revenue_workbook(dataset: DataroomDataset, path: Path) -> None:
    """Write revenue summary workbook."""

    wb = Workbook()
    ws = wb.active
    ws.title = "Revenue Summary"
    ws.append(["Year", "Category", "Revenue ($M)"])
    for line in dataset.revenue_lines:
        ws.append([line.year, line.category, line.revenue_millions])
    _style_header(ws)
    _autosize(ws)

    totals = wb.create_sheet("Annual Totals")
    totals.append(["Year", "Revenue ($M)"])
    for year in sorted({line.year for line in dataset.revenue_lines}):
        totals.append([year, dataset.revenue_total(year)])
    totals.append(["YoY Growth 2024-2025", f"{dataset.revenue_growth_pct(2024, 2025)}%"])
    _style_header(totals)
    _autosize(totals)

    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)


def write_employee_workbook(dataset: DataroomDataset, path: Path) -> None:
    """Write employee roster workbook."""

    wb = Workbook()
    ws = wb.active
    ws.title = "Employee Roster"
    ws.append(["Name", "Role", "Location", "Annual Salary", "Start Date"])
    for employee in dataset.employees:
        ws.append([
            employee.name,
            employee.role,
            employee.location,
            employee.annual_salary,
            employee.start_date,
        ])
    _style_header(ws)
    _autosize(ws)

    path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(path)
