import { apiUrl } from "../api/client";

export interface ChatRequestPayload {
  message: string;
  chat_id?: string;
  /** When set, the API embeds the question and retrieves similar chunks for this project (RAG). */
  project_id?: number;
}

export interface ChatResponsePayload {
  chat_id: string | null;
  response: string;
}

interface ApiErrorPayload {
  detail?: string;
}

export async function submitChat(payload: ChatRequestPayload): Promise<ChatResponsePayload> {
  const response = await fetch(apiUrl("/chat"), {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    let detail = `Chat request failed with status ${response.status}`;
    try {
      const errorBody = (await response.json()) as ApiErrorPayload;
      if (typeof errorBody.detail === "string" && errorBody.detail.trim()) {
        detail = errorBody.detail;
      }
    } catch {
      // Keep default status message when response body is not JSON.
    }
    throw new Error(detail);
  }

  const body: unknown = await response.json();
  const data = body as Partial<ChatResponsePayload>;
  return {
    chat_id: data.chat_id ?? null,
    response: typeof data.response === "string" ? data.response : "",
  };
}
