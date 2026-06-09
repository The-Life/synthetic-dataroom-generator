from openpyxl import load_workbook
from typer.testing import CliRunner

from synthetic_dataroom.cli import app


def test_revenue_workbook_contains_totals_and_growth(tmp_path):
    output = tmp_path / "sample-dataroom"
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--output", str(output)])

    assert result.exit_code == 0, result.output
    wb = load_workbook(output / "revenue_summary.xlsx", data_only=True)
    assert "Revenue Summary" in wb.sheetnames
    assert "Annual Totals" in wb.sheetnames
    totals = wb["Annual Totals"]
    rows = list(totals.iter_rows(values_only=True))
    assert (2024, 22.2) in rows
    assert (2025, 24.8) in rows
    assert ("YoY Growth 2024-2025", "11.7%") in rows


def test_employee_workbook_contains_management_roster(tmp_path):
    output = tmp_path / "sample-dataroom"
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--output", str(output)])

    assert result.exit_code == 0, result.output
    wb = load_workbook(output / "hr/employee_roster.xlsx", data_only=True)
    ws = wb["Employee Roster"]
    names = [row[0] for row in ws.iter_rows(min_row=2, values_only=True)]
    assert "Maya Patel" in names
    assert "James Whitaker" in names
