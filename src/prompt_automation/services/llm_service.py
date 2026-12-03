
import time

from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

from prompt_automation.config import Settings


class ModelExecutionError(Exception):
    """Raised when all configured model attempts fail."""


def create_model(model_name: str, api_key: str, timeout: int):
    """Create a Gemini model instance."""

    return ChatGoogleGenerativeAI(
        model=model_name,
        google_api_key=api_key,
        max_retries=0,
        timeout=timeout,
        temperature=0,
    )


def is_temporary_error(error: Exception) -> bool:
    """Identify errors that may recover after retrying."""

    message = str(error).upper()

    temporary_indicators = (
        "503",
        "UNAVAILABLE",
        "429",
        "RESOURCE_EXHAUSTED",
        "500",
        "INTERNAL",
        "504",
        "DEADLINE_EXCEEDED",
        "TIMEOUT",
    )

    return any(
        indicator in message
        for indicator in temporary_indicators
    )


def generate_structured_output(
    settings: Settings,
    system_prompt: str,
    user_prompt: str,
    output_schema: type[BaseModel],
) -> BaseModel:
    """
    Generate and validate structured output.

    Attempts the primary model with retries.
    Uses the fallback model after temporary failures.
    """

    def invoke_model(model_name: str) -> BaseModel:

        model = create_model(
            model_name,
            settings.google_api_key,
            settings.request_timeout,
        )

        structured_model = model.with_structured_output(
            output_schema,
            method="json_schema",
        )

        result = structured_model.invoke(
            [
                ("system", system_prompt),
                ("human", user_prompt),
            ]
        )

        if isinstance(result, BaseModel):
            return output_schema.model_validate(
                result.model_dump()
            )

        return output_schema.model_validate(result)

    for attempt in range(settings.max_retries):

        try:
            print(
                f"\nPrimary model: {settings.gemini_model}"
            )
            print(
                f"Attempt {attempt + 1}/"
                f"{settings.max_retries}"
            )

            result = invoke_model(settings.gemini_model)

            print("Primary model succeeded.")

            return result

        except Exception as error:

            if not is_temporary_error(error):
                raise ModelExecutionError(
                    f"Primary model failed: {error}"
                ) from error

            if attempt < settings.max_retries - 1:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Temporary failure. "
                    f"Retrying in {wait_time} seconds."
                )

                time.sleep(wait_time)

    print("\nPrimary model unavailable.")
    print("Activating fallback model...")

    try:

        result = invoke_model(settings.fallback_model)

        print("Fallback model succeeded.")

        return result

    except Exception as error:

        raise ModelExecutionError(
            "Both primary and fallback execution failed. "
            f"Fallback error type: {type(error).__name__}"
        ) from error
