# Prompt Automation Challenge

An AI-powered prompt automation system built with Python, LangChain, and Google Gemini to evaluate automation feasibility across different business and technology scenarios.

The application processes three distinct challenge scenarios, generates structured AI assessments, validates the generated responses using Pydantic schemas, and saves the results as JSON reports.

## Project Overview

This project explores how AI-powered prompt engineering and structured output generation can support technology feasibility analysis and responsible automation decisions.

It addresses three challenge scenarios:

| Task | Scenario | Criticality |
|---|---|---|
| 1 | E-commerce automation feasibility | Medium |
| 2 | Medical automation safety assessment | High |
| 3 | Conventional AI vs. Quantum Computing | Low, Medium, High |

## Key Features

- **Structured AI responses:** Uses LangChain and Google Gemini to generate schema-constrained outputs.
- **Input and output validation:** Uses Pydantic models to validate generated reports and enforce quantity requirements.
- **Retry and fallback handling:** Implements retry handling for temporary model failures and a fallback model.
- **Three independent assessments:** Supports e-commerce, medical automation, and quantum computing scenarios.
- **JSON report generation:** Saves validated reports in a dedicated outputs directory.
- **Configuration management:** Loads API credentials and application settings through environment variables.
- **Automated testing:** Includes pytest tests for prompts, schemas, and task execution.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | LLM orchestration and structured output |
| Google Gemini | AI model for assessment generation |
| Pydantic | Data validation and structured schemas |
| python-dotenv | Environment configuration |
| pytest | Automated testing |
| Ruff | Linting |
| Mypy | Static type checking |
| Bandit | Python security analysis |

## Project Architecture

```text
prompt-automation-challenge/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── pyproject.toml
├── README.md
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

## How It Works

The application follows a modular execution pipeline:

1. **Configuration loading:** Reads the Gemini API key, model names, and runtime settings.
2. **Task selection:** Selects one of the three challenge scenarios.
3. **Prompt construction:** Loads the corresponding system and user prompts.
4. **Model invocation:** Sends the prompts to the configured Gemini model through LangChain.
5. **Structured response generation:** Requests output matching the corresponding Pydantic schema.
6. **Validation:** Checks the generated response against the required fields and constraints.
7. **Error handling:** Handles eligible temporary failures and attempts fallback execution.
8. **Report generation:** Saves the validated response as a JSON file.

## Challenge Tasks

### Task 1 — E-commerce Automation Feasibility

Evaluates the feasibility of AI-powered automation in medium-criticality e-commerce operations.

The assessment covers:

- Automation opportunities.
- Expected benefits.
- Operational and technical risks.
- Risk mitigation strategies.
- Human oversight requirements.
- Overall implementation recommendation.

The output schema enforces exactly five automation opportunities and five benefits.

### Task 2 — Medical Automation Safety Assessment

Evaluates the opportunities and risks of introducing AI automation into high-criticality medical environments.

The assessment covers:

- Potential advantages of medical automation.
- Limitations and disadvantages.
- Safety and operational risks.
- Risk mitigation strategies.
- Clinical oversight.
- Responsible implementation recommendations.

The output schema enforces exactly five pros and five cons.

### Task 3 — Conventional AI vs. Quantum Computing

Compares conventional AI and quantum computing across three criticality levels:

- Low criticality.
- Medium criticality.
- High criticality.

Each assessment evaluates feasibility, conventional AI applications, quantum computing applications, and practical limitations.

The report also contains exactly five comparison points and a final technology recommendation.

## Installation and Setup

### Prerequisites

- Python 3.11 or later.
- Git.
- A Google Gemini API key.
- Visual Studio Code or another Python development environment.

### 1. Clone the repository

```bash
git clone https://github.com/jakkamsettibhuvanteja-ui/prompt-automation-challenge
cd prompt-automation-challenge
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual repository URL.

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Add your Gemini API key:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

GEMINI_MODEL=YOUR_PRIMARY_MODEL
GEMINI_FALLBACK_MODEL=YOUR_FALLBACK_MODEL

APP_ENV=development
LOG_LEVEL=INFO
MAX_RETRIES=3
REQUEST_TIMEOUT=60
```

Use the actual model names configured for your project.

**Security:** Never commit your `.env` file or expose your API key publicly.

## Running the Application

Execute an individual task:

**Task 1 — E-commerce**

```bash
python -m prompt_automation.main --task 1
```

**Task 2 — Medical Automation**

```bash
python -m prompt_automation.main --task 2
```

**Task 3 — Quantum Computing**

```bash
python -m prompt_automation.main --task 3
```

**Execute all tasks**

```bash
python -m prompt_automation.main --task all
```

Generated reports are saved in the `outputs/` directory.

## Testing

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

Run code-quality checks:

```bash
ruff check src tests
```

Run Python compilation:

```bash
python -m compileall -q src tests
```

Run static type checking:

```bash
python -m mypy src
```

Run security analysis:

```bash
python -m bandit -r src
```

Check dependency consistency:

```bash
python -m pip check
```

## Security Considerations

- API credentials are loaded through environment variables.
- `.env` is excluded from Git using `.gitignore`.
- `.env.example` provides a safe configuration template.
- Pydantic validates generated structured responses.
- Bandit is used to identify common Python security issues.
- Dependency auditing can be performed using `pip-audit`.

## Limitations

- Generated assessments depend on the quality and availability of the selected language model.
- Structured output validation ensures data structure and field constraints, but does not independently establish factual accuracy.
- Model availability, API quotas, latency, and network conditions can affect execution.
- Quantum computing recommendations must account for the current limitations of available hardware and the lack of demonstrated practical advantage for many real-world workloads.
- High-criticality medical decisions require qualified clinical oversight and must not be delegated to an AI system without appropriate validation and governance.

## Future Improvements

- Add more challenge scenarios and configurable prompt templates.
- Introduce structured logging and improved execution observability.
- Add integration tests using mocked model responses.
- Improve retry policies and timeout handling.
- Add report comparison and export functionality.
- Introduce a web-based interface for task selection and report visualization.

## Author

Developed as part of the Prompt Automation Challenge.

## License

Add an appropriate license before distributing this project publicly.
