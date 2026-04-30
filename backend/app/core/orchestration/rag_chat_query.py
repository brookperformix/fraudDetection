from __future__ import annotations

from app.core.config import settings
from app.core.llm import get_openai_embedding_client, get_openai_llm_connection
from app.data.models import ChatRequest, ChatResponse, DocumentChunk, LLMQuery
from app.data.sources import get_session
from app.data.sources.document_chunks import search_similar_chunks_by_project


class RagChatQuery:
    """
    Embed the user question, retrieve similar chunks for a project, then call the chat model.
    """

    _SYSTEM_PREAMBLE = (
        "You are an assistant helping city engineering staff. Use ONLY the context excerpts "
        "below to answer. If the question cannot be answered from the context, say so clearly "
        "and do not invent facts. When helpful, mention which excerpt supports your answer."
    )

    def run(self, request: ChatRequest) -> ChatResponse:
        if request.project_id is None:
            raise ValueError("RagChatQuery requires project_id.")

        embed_client = get_openai_embedding_client()
        query_vectors = embed_client.embed_texts([request.message])
        query_embedding = query_vectors[0]

        db = get_session()
        try:
            chunks = search_similar_chunks_by_project(
                db=db,
                project_id=request.project_id,
                query_embedding=query_embedding,
                limit=settings.rag_top_k,
            )
        finally:
            db.close()

        context_block = self._format_context(chunks, max_chars=settings.rag_max_context_chars)
        if context_block:
            system_prompt = f"{self._SYSTEM_PREAMBLE}\n\nContext excerpts:\n{context_block}"
        else:
            system_prompt = (
                f"{self._SYSTEM_PREAMBLE}\n\n"
                "No embedded document chunks were found for this project. "
                "Say that you have no retrieved context and answer only with general guidance if appropriate."
            )

        llm_query = LLMQuery(prompt=request.message, system_prompt=system_prompt)
        raw_response = get_openai_llm_connection().submit(llm_query)
        content = self._extract_content(raw_response)
        return ChatResponse(chat_id=request.chat_id, response=content)

    @staticmethod
    def _format_context(chunks: list[DocumentChunk], *, max_chars: int) -> str:
        if not chunks:
            return ""

        parts: list[str] = []
        total = 0
        separator_len = 6  # len("\n\n---\n\n")

        for chunk in chunks:
            block = (
                f"[chunk id={chunk.id} document_id={chunk.document_id} index={chunk.chunk_index}]\n"
                f"{chunk.content}"
            )
            next_total = total + len(block) + (separator_len if parts else 0)
            if next_total > max_chars:
                break
            parts.append(block)
            total = next_total

        return "\n\n---\n\n".join(parts)

    @staticmethod
    def _extract_content(raw_response: dict) -> str:
        choices = raw_response.get("choices")
        if not choices:
            return ""

        first_choice = choices[0] if isinstance(choices, list) else {}
        message = first_choice.get("message", {}) if isinstance(first_choice, dict) else {}
        content = message.get("content", "")
        return content if isinstance(content, str) else ""
