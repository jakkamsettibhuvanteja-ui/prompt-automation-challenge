# Challenge Specification

## Objective

Develop a modular Python-based prompt automation system capable of evaluating AI automation feasibility, safety considerations, and emerging technology applications across three challenge scenarios.

## Task 1: E-commerce Automation

**Criticality:** Medium

Evaluate AI automation opportunities in e-commerce operations.

Required output:
- Feasibility assessment.
- Exactly five automation opportunities.
- Exactly five benefits.
- At least three risks.
- Risk explanations and mitigation strategies.
- Human oversight requirements.
- Final recommendation.

## Task 2: Medical Automation

**Criticality:** High

Evaluate the advantages, disadvantages, and safety implications of AI automation in medical environments.

Required output:
- Feasibility assessment.
- Exactly five pros.
- Exactly five cons.
- At least three risks.
- Exactly five mitigation strategies.
- Human oversight requirements.
- Final recommendation.

## Task 3: Quantum Computing Feasibility

**Criticality:** Low, Medium, and High

Compare conventional AI and quantum computing across different criticality levels.

Required output:
- Exactly three criticality assessments.
- One assessment each for low, medium, and high.
- Conventional AI role for each level.
- Quantum computing role for each level.
- Key limitations for each level.
- Exactly five AI-versus-quantum comparison points.
- At least three risks and limitations.
- Final recommendation.

## Technical Requirements

- Python-based modular implementation.
- LangChain integration with Google Gemini.
- Structured output generation.
- Pydantic schema validation.
- Error handling and fallback model support.
- JSON report generation.
- Environment-based secret management.
- Automated tests.

## Validation Strategy

The project uses:
- Pytest for automated tests.
- Pydantic for schema validation.
- Ruff for linting.
- Mypy for static type checking.
- Bandit for security analysis.
- pip-audit for dependency vulnerability checks.

## Expected Deliverables

1. Source code.
2. Prompt templates for all three tasks.
3. Pydantic output schemas.
4. Generated JSON reports.
5. Automated tests.
6. Installation and execution documentation.
7. Security and configuration files.