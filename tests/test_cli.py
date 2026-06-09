from typer.testing import CliRunner

from synthetic_dataroom.cli import app


def test_cli_help_displays_generate_command():
    runner = CliRunner()

    result = runner.invoke(app, ["--help"])

    assert result.exit_code == 0
    assert "generate" in result.output


def test_unknown_preset_fails(tmp_path):
    runner = CliRunner()

    result = runner.invoke(app, ["generate", "--preset", "unknown", "--output", str(tmp_path)])

    assert result.exit_code != 0
    assert "Unsupported preset" in result.output
