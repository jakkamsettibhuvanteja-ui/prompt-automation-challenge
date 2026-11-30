
import pytest
from pydantic import ValidationError

from prompt_automation.schemas.task_schemas import (
    EcommerceReport,
    MedicalReport,
    QuantumComparison,
)


def test_medical_report_requires_five_pros():
    with pytest.raises(ValidationError):
        MedicalReport(
            title="Medical Automation",
            feasibility="Medical automation requires careful human supervision.",
            pros=["Only one advantage"],
            cons=["One disadvantage"],
            risks=[],
            mitigation_strategies=[],
            human_oversight="Doctors must supervise clinical decisions.",
            recommendation="Use AI only with appropriate clinical oversight.",
        )


def test_ecommerce_requires_five_opportunities():
    with pytest.raises(ValidationError):
        EcommerceReport(
            title="E-commerce Automation",
            feasibility="AI can automate several e-commerce operations.",
            automation_opportunities=["Order tracking"],
            benefits=["Faster processing"],
            risks=[],
            human_oversight="Humans should supervise exceptional cases.",
            recommendation="Use AI with appropriate controls.",
        )
def create_valid_quantum_report():
    levels = ["low", "medium", "high"]

    assessments = [
        {
            "level": level,
            "feasibility": (
                f"Feasibility assessment for {level} criticality "
                "tasks with realistic implementation considerations."
            ),
            "conventional_ai_role": (
                "Conventional AI provides established capabilities "
                "for suitable computational workloads."
            ),
            "quantum_computing_role": (
                "Quantum computing has specialized potential "
                "but remains limited by current hardware."
            ),
            "key_limitation": (
                "Hardware maturity and practical performance "
                "must be evaluated against classical alternatives."
            ),
        }
        for level in levels
    ]

    return {
        "title": "Quantum Computing Feasibility Assessment",
        "criticality_assessments": assessments,
        "comparison_points": [
            "Operating principles of classical and quantum systems.",
            "Data processing and input requirements.",
            "Current technological maturity and availability.",
            "Practical application areas and limitations.",
            "Scalability, reliability, and fault tolerance.",
        ],
        "risks_and_limitations": [
            "Quantum noise and decoherence affect computation.",
            "Specialized hardware creates significant infrastructure costs.",
            "Practical quantum advantage is not established for many workloads.",
        ],
        "recommendation": (
            "Use conventional AI for production automation today "
            "and evaluate quantum computing for specialized research "
            "when measurable advantages become available."
        ),
    }


def test_quantum_schema_accepts_all_criticality_levels():
    report = QuantumComparison.model_validate(
        create_valid_quantum_report()
    )

    assert len(report.criticality_assessments) == 3


def test_quantum_schema_rejects_duplicate_criticality_levels():
    data = create_valid_quantum_report()

    data["criticality_assessments"][2]["level"] = "low"

    with pytest.raises(ValidationError):
        QuantumComparison.model_validate(data)