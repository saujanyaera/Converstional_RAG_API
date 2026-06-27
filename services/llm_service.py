from openai import OpenAI
import json

from core.config import get_settings
from core.types import BookingExtraction, BookingState, IntentResult
from dotenv import load_dotenv
load_dotenv()
_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def extract_booking_details(
    message: str,
    current_state: BookingState | None = None,
) -> BookingExtraction:
    settings = get_settings()
    state_context = ""
    if current_state:
        state_context = f"""
Current collected booking data:
{json.dumps(current_state, indent=2)}

Use this to interpret short follow-up answers (e.g. a name when asked for a name).
"""

    response = _get_client().chat.completions.create(
        model=settings.openai_chat_model,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": f"""
Extract interview booking information from the user message.

Return JSON only with these keys:
- name (string or null)
- email (string or null)
- date (YYYY-MM-DD or null)
- time (HH:MM 24-hour format or null)

Only populate fields explicitly mentioned or clearly implied in the message.
{state_context}
""",
            },
            {"role": "user", "content": message},
        ],
    )

    return json.loads(response.choices[0].message.content)
