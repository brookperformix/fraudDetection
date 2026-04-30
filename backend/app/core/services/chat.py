from app.core.orchestration import RagChatQuery, SimpleChatQuery
from app.data.models import ChatRequest, ChatResponse


def submit_chat(request: ChatRequest) -> ChatResponse:
    """Service layer bridge for chat submission."""
    if request.project_id is not None:
        orchestrator = RagChatQuery()
        return orchestrator.run(request)
    orchestrator = SimpleChatQuery()
    return orchestrator.run(request)
