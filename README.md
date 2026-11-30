# Prompt Automation Challenge

<p align="center">
  <strong>Structured AI Assessments for Responsible Automation and Technology Feasibility</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white" alt="Python 3.11+">
  <img src="https://img.shields.io/badge/LangChain-LLM%20Orchestration-green" alt="LangChain">
  <img src="https://img.shields.io/badge/Google%20Gemini-AI%20Models-4285F4?logo=google" alt="Google Gemini">
  <img src="https://img.shields.io/badge/Pydantic-Structured%20Validation-E92063" alt="Pydantic">
  <img src="https://img.shields.io/badge/Pytest-Testing-0A9EDC?logo=pytest" alt="Pytest">
</p>

An AI-powered prompt automation application built with **Python, LangChain, and Google Gemini** to evaluate automation feasibility, operational risks, and technology suitability across three distinct challenge scenarios.

The system combines structured prompt engineering, schema-based response validation, configurable LLM execution, retry and fallback handling, and automated JSON report generation to produce consistent, machine-readable assessments.

---

## 1. Problem Statement

Organizations increasingly evaluate artificial intelligence and emerging computing technologies for automating business-critical and operational workflows. However, adopting automation without assessing feasibility, reliability, risks, and appropriate human oversight can lead to ineffective or unsafe decisions.

This project addresses that challenge by developing a modular AI-powered assessment system.

Rather than relying on unrestricted LLM-generated text, the application uses structured prompts and Pydantic schemas to enforce output requirements, validate generated assessments, and produce reusable JSON reports.

The project evaluates three scenarios covering different levels of criticality and technology maturity.

## 2. Challenge Scenarios

| Task | Assessment | Criticality | Primary Objective |
|---|---|---|---|
| 01 | E-commerce Automation | Medium | Evaluate automation opportunities, benefits, risks, and implementation feasibility |
| 02 | Medical Automation Safety | High | Assess potential benefits, limitations, safety risks, and clinical oversight requirements |
| 03 | Conventional AI vs. Quantum Computing | Low, Medium, High | Compare the suitability of conventional AI and quantum computing across three criticality levels |

### Task 01 — E-commerce Automation Feasibility

Evaluates the suitability of AI-driven automation in medium-criticality e-commerce operations.

The assessment covers:
- Practical automation opportunities.
- Expected operational and business benefits.
- Technical, operational, and security risks.
- Risk mitigation considerations.
- Human oversight requirements.
- Overall implementation feasibility and recommendation.

**Output constraints:** Exactly 5 automation opportunities, exactly 5 benefits, and at least 3 risks.

### Task 02 — Medical Automation Safety Assessment

Evaluates the responsible use of AI automation in high-criticality medical environments, with particular emphasis on patient safety and clinical accountability.

The assessment covers:
- Potential advantages of medical automation.
- Disadvantages and operational limitations.
- Safety and reliability risks.
- Risk mitigation strategies.
- Clinical supervision and human intervention.
- Responsible implementation recommendations.

**Output constraints:** Exactly 5 pros, exactly 5 cons, at least 3 risks, and exactly 5 mitigation strategies.

Medical automation is assessed with a safety-first approach. AI-generated assessments are not a substitute for qualified clinical judgment or validated medical decision-making systems.

### Task 03 — Conventional AI vs. Quantum Computing

Compares conventional AI approaches with quantum computing for applications involving different levels of criticality.

The assessment considers:

- Low-criticality applications.
- Medium-criticality applications.
- High-criticality applications.
- Feasibility of conventional AI.
- Potential and current limitations of quantum computing.
- Technology suitability and implementation recommendations.

**Output constraints:** Exactly 3 criticality assessments (one each for low, medium, and high), exactly 5 comparison points, and at least 3 risks and limitations.

The assessment distinguishes current practical capabilities from potential future applications of quantum computing.

---

## 3. Key Features

| Feature | Implementation |
|---|---|
| Structured LLM generation | LangChain with Google Gemini |
| Prompt engineering | Separate system and user prompts for each scenario |
| Schema validation | Pydantic models with field and quantity constraints |
| Model resilience | Configurable retry handling and fallback model |
| Configuration management | Environment-based settings using `python-dotenv` |
| Error handling | Application-level execution and model error handling |
| Report persistence | Validated JSON reports in a dedicated output directory |
| Automated testing | Pytest tests covering prompts, schemas, and task execution |
| Code quality | Ruff, Mypy, and Bandit tooling |

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | LLM integration and structured output orchestration |
| Google Gemini | Language model for assessment generation |
| Pydantic | Structured data modelling and validation |
| python-dotenv | Environment variable management |
| pytest | Automated testing |
| Ruff | Linting and code quality |
| Mypy | Static type checking |
| Bandit | Python security analysis |
| Git and GitHub | Version control and source code hosting |

---

## 5. System Architecture

The application follows a modular execution pipeline that separates configuration, prompt design, model execution, validation, and report persistence.

```text
                   USER
                     |
                     v
             Task Selection (CLI)
                     |
                     v
             Configuration Loader
                (.env / Settings)
                     |
                     v
               Prompt Selection
           /         |          \
          v          v           v
      E-commerce   Medical     Quantum
       Prompt      Prompt      Prompt
          \          |           /
           \         |          /
                     v
              LangChain Service
                     |
                     v
                Google Gemini
               Primary Model
                     |
              Retry / Fallback
                     |
                     v
            Structured Response
                     |
                     v
             Pydantic Validation
                     |
               Valid Response
                     |
                     v
              Report Persistence
                     |
                     v
              outputs/*.json
```

### Architecture Components

**1. Configuration Layer**

Loads the API key, model identifiers, and application settings from environment variables. Credentials are not intended to be hardcoded in the source code.

**2. Prompt Layer**

Maintains independent system and user prompts for the three challenge scenarios. Each prompt defines the assessment objectives and expected response requirements.

**3. LLM Service Layer**

Integrates with Google Gemini through LangChain. It requests schema-constrained responses and handles eligible temporary failures using retry and fallback mechanisms.

**4. Schema Layer**

Defines Pydantic models for the assessment reports. It enforces required fields, data types, minimum lengths, and exact quantity constraints.

**5. Task Execution Layer**

Coordinates task execution, validates results, handles application-level failures, and manages report generation.

**6. Output Layer**

Persists validated assessment results as JSON files in the `outputs/` directory.

For additional implementation details, see [`docs/CHALLENGE_SPEC.md`](docs/CHALLENGE_SPEC.md).

---

## 6. Project Structure

```text
prompt-automation-challenge/
│
├── .env.example
├── .gitignore
├── README.md
├── pyproject.toml
├── requirements.txt
│
├── docs/
│   └── CHALLENGE_SPEC.md
│
├── outputs/
│   ├── task1_ecommerce.json
│   ├── task2_medical.json
│   └── task3_quantum.json
│
├── src/
│   └── prompt_automation/
│       ├── __init__.py
│       ├── config.py
│       ├── main.py
│       │
│       ├── prompts/
│       │   ├── task1_ecommerce.py
│       │   ├── task2_medical.py
│       │   └── task3_quantum.py
│       │
│       ├── schemas/
│       │   └── task_schemas.py
│       │
│       └── services/
│           ├── llm_service.py
│           └── task_service.py
│
└── tests/
    ├── test_prompts.py
    ├── test_schemas.py
    └── test_task_service.py
```

The local `.env` file and virtual environment are intentionally excluded from version control.

---

## 7. Installation and Setup

### Prerequisites

- Python 3.11 or later.
- Git.
- A valid Google Gemini API key.
- Internet connectivity for model API requests.

### Step 1 — Clone the repository

```bash
git clone https://github.com/jakkamsettibhuvanteja-ui/prompt-automation-challenge.git
cd prompt-automation-challenge
```

### Step 2 — Create a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python -m venv .venv
source .venv/bin/activate
```

### Step 3 — Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install -e .
```

### Step 4 — Configure environment variables

Create a local `.env` file from the example configuration.

**Windows PowerShell**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS**

```bash
cp .env.example .env
```

Open `.env` and configure your credentials and model settings:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

GEMINI_MODEL=YOUR_PRIMARY_MODEL
GEMINI_FALLBACK_MODEL=YOUR_FALLBACK_MODEL

APP_ENV=development
LOG_LEVEL=INFO
MAX_RETRIES=3
REQUEST_TIMEOUT=60
```

Use model identifiers supported by your Google Gemini API account.

**Security:** Never commit `.env`, publish API credentials, or include real keys in source files or documentation.

---

## 8. Running the Application

Run an individual assessment using the command-line interface.

**Task 1 — E-commerce Automation**

```bash
python -m prompt_automation.main --task 1
```

**Task 2 — Medical Automation**

```bash
python -m prompt_automation.main --task 2
```

**Task 3 — Quantum Computing Comparison**

```bash
python -m prompt_automation.main --task 3
```

**Execute all three assessments**

```bash
python -m prompt_automation.main --task all
```

Generated reports are saved in the `outputs/` directory after successful execution and validation.

---

## 9. Generated Reports

The application produces three structured JSON reports:

| Report | File |
|---|---|
| E-commerce feasibility assessment | [`task1_ecommerce.json`](outputs/task1_ecommerce.json) |
| Medical automation safety assessment | [`task2_medical.json`](outputs/task2_medical.json) |
| Quantum computing comparison | [`task3_quantum.json`](outputs/task3_quantum.json) |

These reports provide machine-readable assessment results and can be reused for further analysis, review, or integration into other applications.

---

## 10. Testing and Quality Assurance

The project includes automated tests for prompt requirements, schema validation, and task execution.

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

Run code-quality checks:

**Linting**

```bash
ruff check src tests
```

**Static type checking**

```bash
python -m mypy src
```

**Security analysis**

```bash
python -m bandit -r src
```

**Python compilation**

```bash
python -m compileall -q src tests
```

**Dependency consistency**

```bash
python -m pip check
```

These checks help identify implementation errors, schema issues, common security concerns, and dependency conflicts.

---

## 11. Security and Reliability

Security and reliability are important considerations when integrating external language models.

The project incorporates the following practices:

- API credentials are loaded from environment variables.
- `.env` is excluded from Git through `.gitignore`.
- `.env.example` contains configuration placeholders rather than credentials.
- Pydantic schemas validate generated responses before report persistence.
- Retry and fallback handling improve resilience to eligible temporary model failures.
- Report persistence uses validation and controlled output paths.
- Bandit supports static analysis for common Python security issues.

Structured output validation improves consistency but does not independently guarantee factual correctness, safety, or regulatory compliance.

---

## 12. Limitations and Responsible AI Considerations

- Generated assessments depend on model quality, prompt design, and available context.
- Schema validation verifies structure and defined constraints, not the factual accuracy of every generated statement.
- API availability, quotas, network conditions, and model behaviour may affect execution.
- Quantum computing remains subject to hardware, scalability, error-correction, and practical advantage limitations.
- High-criticality medical applications require qualified clinical oversight, rigorous validation, and appropriate governance.
- AI-generated recommendations should support informed evaluation rather than replace expert judgment.

---

## 13. Future Enhancements

Potential improvements include:

- Additional assessment scenarios and reusable prompt templates.
- Structured application logging and execution monitoring.
- Expanded integration tests with mocked model responses.
- More configurable retry and timeout behaviour.
- Report comparison and export capabilities.
- A web-based interface for task execution and report visualization.
- Continuous integration workflows for automated quality checks.

---

## 14. Author

**Developed by:** Bhuvan Teja Jakkamsetti

**GitHub:** [@jakkamsettibhuvanteja-ui](https://github.com/jakkamsettibhuvanteja-ui)

**Project:** [Prompt Automation Challenge](https://github.com/jakkamsettibhuvanteja-ui/prompt-automation-challenge)

---

## License

No license has been added to this repository yet. All rights are reserved by the project author unless a license is added.