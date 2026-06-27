from openai import OpenAI
import json

from core.config import get_settings
from core.types import IntentResult
from dotenv import load_dotenv
load_dotenv()
_client: OpenAI | None = None


def _get_client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI()
    return _client


def detect_intent(message: str) -> IntentResult:
    settings = get_settings()
    response = _get_client().chat.completions.create(
        model=settings.openai_chat_model,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": """
Classify the user's intent.

Return JSON only with one of:
{"intent": "booking"}
{"intent": "rag"}

Use "booking" when the user wants to schedule, book, or reserve an interview.
Use "rag" for informational questions about documents, company, or general topics.
""",
            },
            {"role": "user", "content": message},
        ],
    )
    return json.loads(response.choices[0].message.content)
