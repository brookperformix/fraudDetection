from app.core.llm import get_openai_llm_connection
from app.data.models import ChatRequest, ChatResponse, LLMQuery


class SimpleChatQuery:
    """
    Minimal orchestrator for straight-through chat requests.

    Current behavior ignores `chat_id` context and issues a single LLM call.
    """

    def run(self, request: ChatRequest) -> ChatResponse:
        llm_query = LLMQuery(prompt=request.message)
        raw_response = get_openai_llm_connection().submit(llm_query)

        content = self._extract_content(raw_response)
        return ChatResponse(chat_id=request.chat_id, response=content)

    @staticmethod
    def _extract_content(raw_response: dict) -> str:
        choices = raw_response.get("choices")
        if not choices:
            return ""

        first_choice = choices[0] if isinstance(choices, list) else {}
        message = first_choice.get("message", {}) if isinstance(first_choice, dict) else {}
        content = message.get("content", "")
        return content if isinstance(content, str) else ""
