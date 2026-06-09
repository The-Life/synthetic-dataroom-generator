"""Command-line interface for synthetic dataroom generation."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer

from synthetic_dataroom.generators import build_northstar_dental_dataset
from synthetic_dataroom.writer import DataroomWriter

app = typer.Typer(
    name="synthetic-dataroom",
    help="Generate realistic synthetic business datarooms for RAG and AI analyst testing.",
    no_args_is_help=True,
)

PRESETS = {
    "northstar-dental": build_northstar_dental_dataset,
}


@app.callback()
def root() -> None:
    """Generate realistic synthetic business datarooms."""


@app.command()
def generate(
    preset: Annotated[
        str,
        typer.Option(
            "--preset",
            help="Dataset preset to generate. Currently supported: northstar-dental.",
        ),
    ] = "northstar-dental",
    output: Annotated[
        Path,
        typer.Option(
            "--output",
            "-o",
            help="Output directory for the generated dataroom.",
        ),
    ] = Path("sample-dataroom"),
    overwrite: Annotated[
        bool,
        typer.Option(
            "--overwrite",
            help="Replace output directory if it already exists and is not empty.",
        ),
    ] = False,
) -> None:
    """Generate a synthetic dataroom."""

    if preset not in PRESETS:
        supported = ", ".join(sorted(PRESETS))
        raise typer.BadParameter(f"Unsupported preset {preset!r}. Supported presets: {supported}")

    dataset = PRESETS[preset]()
    try:
        generated_path = DataroomWriter(output, overwrite=overwrite).write(dataset)
    except FileExistsError as exc:
        typer.secho(str(exc), fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1) from exc

    typer.secho(f"Generated {dataset.company.name} dataroom at {generated_path}", fg=typer.colors.GREEN)


def main() -> None:
    app()
