
from prompt_automation.prompts.task1_ecommerce import (
    SYSTEM_PROMPT as ECOMMERCE_PROMPT,
)
from prompt_automation.prompts.task1_ecommerce import (
    USER_PROMPT as ECOMMERCE_USER_PROMPT,
)
from prompt_automation.prompts.task2_medical import (
    SYSTEM_PROMPT as MEDICAL_PROMPT,
)
from prompt_automation.prompts.task2_medical import (
    USER_PROMPT as MEDICAL_USER_PROMPT,
)
from prompt_automation.prompts.task3_quantum import (
    SYSTEM_PROMPT as QUANTUM_PROMPT,
)
from prompt_automation.prompts.task3_quantum import (
    USER_PROMPT as QUANTUM_USER_PROMPT,
)


def test_all_prompts_exist():
    prompts = [
        ECOMMERCE_PROMPT,
        MEDICAL_PROMPT,
        QUANTUM_PROMPT,
    ]

    for prompt in prompts:
        assert len(prompt) > 500


def test_ecommerce_prompt_requirements():
    prompt = ECOMMERCE_PROMPT.lower()

    assert "exactly five" in prompt
    assert "ecommercereport" in prompt
    assert "risks" in prompt
    assert "human oversight" in prompt


def test_medical_prompt_requirements():
    assert "EXACTLY FIVE" in MEDICAL_PROMPT
    assert "patient safety" in MEDICAL_PROMPT.lower()
    assert "MedicalReport" in MEDICAL_PROMPT


def test_quantum_prompt_requirements():
    assert "EXACTLY FIVE" in QUANTUM_PROMPT
    assert "low" in QUANTUM_PROMPT.lower()
    assert "medium" in QUANTUM_PROMPT.lower()
    assert "high" in QUANTUM_PROMPT.lower()
    assert "QuantumComparison" in QUANTUM_PROMPT


def test_user_prompts_exist():
    assert ECOMMERCE_USER_PROMPT.strip()
    assert MEDICAL_USER_PROMPT.strip()
    assert QUANTUM_USER_PROMPT.strip()
