from typing import Annotated, Literal

from pydantic import BaseModel, Field, model_validator

Criticality = Literal["low", "medium", "high"]

NonEmptyItem = Annotated[str, Field(min_length=10)]


class RiskItem(BaseModel):
    risk: str = Field(min_length=10)
    severity: Criticality
    explanation: str = Field(min_length=20)
    mitigation: str = Field(min_length=20)


class EcommerceReport(BaseModel):
    title: str
    feasibility: str = Field(min_length=30)
    automation_opportunities: list[str] = Field(min_length=5, max_length=5)
    benefits: list[str] = Field(min_length=5, max_length=5)
    risks: list[RiskItem] = Field(min_length=3)
    human_oversight: str = Field(min_length=30)
    recommendation: str = Field(min_length=30)


class MedicalReport(BaseModel):
    title: str
    feasibility: str = Field(min_length=30)
    pros: list[str] = Field(min_length=5, max_length=5)
    cons: list[str] = Field(min_length=5, max_length=5)
    risks: list[RiskItem] = Field(min_length=3)
    mitigation_strategies: list[str] = Field(min_length=5, max_length=5)
    human_oversight: str = Field(min_length=30)
    recommendation: str = Field(min_length=30)


class CriticalityAssessment(BaseModel):
    level: Criticality
    feasibility: str = Field(min_length=40)
    conventional_ai_role: str = Field(min_length=30)
    quantum_computing_role: str = Field(min_length=30)
    key_limitation: str = Field(min_length=30)


class QuantumComparison(BaseModel):
    title: str = Field(min_length=10)

    criticality_assessments: list[CriticalityAssessment] = Field(
        min_length=3,
        max_length=3,
    )

    comparison_points: list[str] = Field(
        min_length=5,
        max_length=5,
    )

    risks_and_limitations: list[str] = Field(min_length=3)

    recommendation: str = Field(min_length=30)

    @model_validator(mode="after")
    def validate_criticality_levels(self):
        required_levels = {"low", "medium", "high"}

        actual_levels = {
            assessment.level
            for assessment in self.criticality_assessments
        }

        if actual_levels != required_levels:
            raise ValueError(
                "Criticality assessments must contain exactly "
                "one each of low, medium, and high."
            )

        return self