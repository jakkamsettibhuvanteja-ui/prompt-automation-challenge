
import json
from pathlib import Path

from pydantic import BaseModel

from prompt_automation.services.llm_service import (
    generate_structured_output,
)


class TaskExecutionError(Exception):
    """Raised when a task cannot be completed."""


def execute_task(
    settings,
    system_prompt: str,
    user_prompt: str,
    output_schema: type[BaseModel],
) -> BaseModel:
    """Execute a task using the configured Gemini models."""

    try:
        return generate_structured_output(
            settings=settings,
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            output_schema=output_schema,
        )

    except Exception as error:
        raise TaskExecutionError(
            f"Task execution failed: {output_schema.__name__}. "
            f"Reason: {type(error).__name__}"
        ) from error


def save_report(
    report: BaseModel,
    filename: str,
) -> Path:
    """Validate and save a report as JSON."""

    if Path(filename).name != filename:
        raise ValueError("Invalid output filename.")

    if not filename.endswith(".json"):
        raise ValueError("Filename must end with .json.")

    validated_report = type(report).model_validate(
        report.model_dump()
    )

    output_directory = Path("outputs")
    output_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path = output_directory / filename

    serialized_data = json.dumps(
        validated_report.model_dump(mode="json"),
        indent=4,
        ensure_ascii=False,
    )

    temporary_path = output_path.with_suffix(".json.tmp")

    try:
        temporary_path.write_text(
            serialized_data,
            encoding="utf-8",
        )

        temporary_path.replace(output_path)

    except OSError:
        temporary_path.unlink(missing_ok=True)
        raise

    return output_path
