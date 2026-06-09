import json

import yaml
from typer.testing import CliRunner

from synthetic_dataroom.cli import app


def test_generate_northstar_creates_expected_files(tmp_path):
    output = tmp_path / "sample-dataroom"
    runner = CliRunner()

    result = runner.invoke(
        app,
        ["generate", "--preset", "northstar-dental", "--output", str(output)],
    )

    assert result.exit_code == 0, result.output
    assert (output / "README.md").exists()
    assert (output / "company_profile.md").exists()
    assert (output / "cim.md").exists()
    assert (output / "revenue_summary.xlsx").exists()
    assert (output / "hr/employee_roster.xlsx").exists()
    assert (output / "risks/risk_register.md").exists()
    assert (output / "metadata/entities.json").exists()
    assert (output / "metadata/contradictions.json").exists()
    assert (output / "metadata/ground_truth_qa.yaml").exists()


def test_generated_markdown_contains_company_and_intentional_cim_claim(tmp_path):
    output = tmp_path / "sample-dataroom"
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--output", str(output)])

    assert result.exit_code == 0, result.output
    cim = (output / "cim.md").read_text()
    profile = (output / "company_profile.md").read_text()
    assert "Northstar Dental Group" in profile
    assert "18.0% year-over-year revenue growth" in cim


def test_metadata_contains_ground_truth_revenue_and_contradiction(tmp_path):
    output = tmp_path / "sample-dataroom"
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--output", str(output)])

    assert result.exit_code == 0, result.output
    entities = json.loads((output / "metadata/entities.json").read_text())
    contradictions = json.loads((output / "metadata/contradictions.json").read_text())
    questions = yaml.safe_load((output / "metadata/ground_truth_qa.yaml").read_text())

    assert entities["company"]["name"] == "Northstar Dental Group"
    assert entities["revenue"]["2024_total_millions"] == 22.2
    assert entities["revenue"]["2025_total_millions"] == 24.8
    assert entities["revenue"]["growth_pct_2024_to_2025"] == 11.7
    assert contradictions[0]["id"] == "C-001"
    assert any(question["id"] == "Q-003" for question in questions)


def test_refuses_to_overwrite_non_empty_directory_without_flag(tmp_path):
    output = tmp_path / "sample-dataroom"
    output.mkdir()
    (output / "existing.txt").write_text("keep me")
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--output", str(output)])

    assert result.exit_code == 1
    assert "Use --overwrite" in result.output
    assert (output / "existing.txt").read_text() == "keep me"


def test_overwrite_replaces_existing_directory(tmp_path):
    output = tmp_path / "sample-dataroom"
    output.mkdir()
    (output / "existing.txt").write_text("replace me")
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--output", str(output), "--overwrite"])

    assert result.exit_code == 0, result.output
    assert not (output / "existing.txt").exists()
    assert (output / "README.md").exists()
