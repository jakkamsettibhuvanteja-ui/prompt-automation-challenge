
import json

import pytest

from prompt_automation.schemas.task_schemas import (
    EcommerceReport,
)
from prompt_automation.services.task_service import (
    TaskExecutionError,
    execute_task,
    save_report,
)


class FakeRunnable:

    def __init__(self, result):
        self.result = result

    def invoke(self, messages):
        assert len(messages) == 2
        return self.result


class FakeLLM:

    def with_structured_output(self, schema, method):
        assert schema == EcommerceReport
        assert method == "json_schema"

        return FakeRunnable(create_valid_report())


def create_valid_report():

    return EcommerceReport(
        title="E-commerce Automation Assessment",
        feasibility=(
            "AI can automate medium-criticality "
            "e-commerce workflows with appropriate controls."
        ),
        automation_opportunities=[
            "Order tracking",
            "Inventory monitoring",
            "Customer support",
            "Product categorization",
            "Return processing",
        ],
        benefits=[
            "Improved efficiency",
            "Reduced processing time",
            "Better scalability",
            "Consistent operations",
            "Improved customer experience",
        ],
        risks=[
            {
                "risk": "Unauthorized transactions",
                "severity": "high",
                "explanation": (
                    "Unauthorized activity may cause "
                    "financial losses."
                ),
                "mitigation": (
                    "Use transaction verification "
                    "and approval controls."
                ),
            },
            {
                "risk": "Incorrect order processing",
                "severity": "medium",
                "explanation": (
                    "Incorrect processing can cause "
                    "delivery and customer issues."
                ),
                "mitigation": (
                    "Validate order data before processing."
                ),
            },
            {
                "risk": "Customer data exposure",
                "severity": "high",
                "explanation": (
                    "Poor access controls may expose "
                    "sensitive customer information."
                ),
                "mitigation": (
                    "Apply encryption and access controls."
                ),
            },
        ],
        human_oversight=(
            "Humans should approve high-value refunds "
            "and suspicious transactions."
        ),
        recommendation=(
            "Adopt controlled AI automation with "
            "human approval for sensitive operations."
        ),
    )


def test_report_saving(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    report = create_valid_report()

    output_path = save_report(
        report,
        "test_ecommerce.json",
    )

    assert output_path.exists()

    saved_data = json.loads(
        output_path.read_text(encoding="utf-8")
    )

    assert saved_data["title"] == report.title
    assert len(saved_data["benefits"]) == 5


def test_invalid_filename():

    report = create_valid_report()

    with pytest.raises(ValueError):
        save_report(report, "../invalid.json")


def test_invalid_extension():

    report = create_valid_report()

    with pytest.raises(ValueError):
        save_report(report, "report.txt")


def test_execute_task_with_invalid_settings():

    class InvalidSettings:
        pass

    with pytest.raises(TaskExecutionError):

        execute_task(
            settings=InvalidSettings(),
            system_prompt="Test system",
            user_prompt="Test user",
            output_schema=EcommerceReport,
        )
