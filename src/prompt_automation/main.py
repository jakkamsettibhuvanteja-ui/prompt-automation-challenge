
import argparse
import logging

from prompt_automation.config import load_settings
from prompt_automation.prompts.task1_ecommerce import (
    SYSTEM_PROMPT as ECOMMERCE_SYSTEM,
)
from prompt_automation.prompts.task1_ecommerce import (
    USER_PROMPT as ECOMMERCE_USER,
)
from prompt_automation.prompts.task2_medical import (
    SYSTEM_PROMPT as MEDICAL_SYSTEM,
)
from prompt_automation.prompts.task2_medical import (
    USER_PROMPT as MEDICAL_USER,
)
from prompt_automation.prompts.task3_quantum import (
    SYSTEM_PROMPT as QUANTUM_SYSTEM,
)
from prompt_automation.prompts.task3_quantum import (
    USER_PROMPT as QUANTUM_USER,
)
from prompt_automation.schemas.task_schemas import (
    EcommerceReport,
    MedicalReport,
    QuantumComparison,
)
from prompt_automation.services.task_service import (
    execute_task,
    save_report,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)



TASKS = {
    "1": {
        "name": "E-commerce",
        "system": ECOMMERCE_SYSTEM,
        "user": ECOMMERCE_USER,
        "schema": EcommerceReport,
        "filename": "task1_ecommerce.json",
    },
    "2": {
        "name": "Medical Automation",
        "system": MEDICAL_SYSTEM,
        "user": MEDICAL_USER,
        "schema": MedicalReport,
        "filename": "task2_medical.json",
    },
    "3": {
        "name": "Quantum Computing",
        "system": QUANTUM_SYSTEM,
        "user": QUANTUM_USER,
        "schema": QuantumComparison,
        "filename": "task3_quantum.json",
    },
}



def run_task(task_id, settings):
    task = TASKS[task_id]

    print("\n" + "=" * 60)
    print(f"TASK {task_id}: {task['name']}")
    print("=" * 60)

    report = execute_task(
        settings=settings,
        system_prompt=task["system"],
        user_prompt=task["user"],
        output_schema=task["schema"],
    )

    output_path = save_report(
        report,
        task["filename"],
    )

    print("\nGenerated Report:")
    print(report.model_dump_json(indent=4))
    print(f"\nReport saved to: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Prompt Automation Challenge"
    )

    parser.add_argument(
        "--task",
        choices=["1", "2", "3", "all"],
        default="all",
        help="Select a task or execute all three.",
    )

    args = parser.parse_args()

    try:
        settings = load_settings()

        print("=" * 60)
        print("PROMPT AUTOMATION CHALLENGE")
        print("=" * 60)

        print(f"Primary model: {settings.gemini_model}")
        print(f"Fallback model: {settings.fallback_model}")

        selected_tasks = (
            list(TASKS.keys())
            if args.task == "all"
            else [args.task]
        )

        successful = 0
        failed = 0

        for task_id in selected_tasks:

            try:
                run_task(task_id, settings)
                successful += 1

            except Exception:
                failed += 1
                logger.exception(
                    "Task %s failed.", task_id
                )

        print("\n" + "=" * 60)
        print("EXECUTION SUMMARY")
        print("=" * 60)
        print(f"Successful tasks: {successful}")
        print(f"Failed tasks: {failed}")

        if failed:
            raise SystemExit(1)

        print("\nAll selected tasks completed successfully!")

    except (ValueError, OSError) as error:
        logger.error("Application configuration error: %s", error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
