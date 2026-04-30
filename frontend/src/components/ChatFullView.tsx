import { FormEvent, useState } from "react";
import { submitChat } from "../services/chatService";
import "./ChatFullView.css";

interface ChatLine {
  id: string;
  role: "user" | "assistant";
  text: string;
}

export default function ChatFullView() {
  const [message, setMessage] = useState<string>("");
  const [projectIdInput, setProjectIdInput] = useState<string>("");
  const [history, setHistory] = useState<ChatLine[]>([]);
  const [isSubmitting, setIsSubmitting] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    const trimmed = message.trim();
    if (!trimmed || isSubmitting) return;

    const userLine: ChatLine = {
      id: `u-${Date.now()}`,
      role: "user",
      text: trimmed,
    };
    setHistory((prev) => [...prev, userLine]);
    setMessage("");
    setError(null);
    setIsSubmitting(true);

    try {
      const projectIdParsed = projectIdInput.trim() === "" ? undefined : Number.parseInt(projectIdInput.trim(), 10);
      const project_id =
        projectIdParsed !== undefined && !Number.isNaN(projectIdParsed) ? projectIdParsed : undefined;

      const result = await submitChat({ message: trimmed, project_id });
      const assistantLine: ChatLine = {
        id: `a-${Date.now()}`,
        role: "assistant",
        text: result.response || "(No response content)",
      };
      setHistory((prev) => [...prev, assistantLine]);
    } catch (error) {
      const messageFromError = error instanceof Error ? error.message : "Unable to fetch a response from the chat API.";
      setError(messageFromError);
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="chat-full-view" aria-label="Chat full view">
      <h1 className="chat-full-view__title">Chat</h1>

      <div className="chat-full-view__messages" aria-live="polite">
        {history.length === 0 ? (
          <p className="chat-full-view__empty">Ask a question to begin.</p>
        ) : (
          history.map((line) => (
            <article
              key={line.id}
              className={`chat-full-view__message chat-full-view__message--${line.role}`}
            >
              <strong className="chat-full-view__role">{line.role === "user" ? "You" : "Assistant"}</strong>
              <p className="chat-full-view__text">{line.text}</p>
            </article>
          ))
        )}
      </div>

      <form className="chat-full-view__composer" onSubmit={handleSubmit}>
        <label className="chat-full-view__label" htmlFor="chat-full-view-project-id">
          Project ID (optional)
        </label>
        <input
          id="chat-full-view-project-id"
          className="chat-full-view__project-id"
          type="text"
          inputMode="numeric"
          value={projectIdInput}
          onChange={(event) => setProjectIdInput(event.target.value)}
          placeholder="e.g. 1 — uses document chunks for RAG"
          disabled={isSubmitting}
          aria-describedby="chat-full-view-project-hint"
        />
        <p id="chat-full-view-project-hint" className="chat-full-view__hint">
          Leave blank for a general chat. Enter a project id to ground answers in ingested documents for that project.
        </p>
        <label className="chat-full-view__label" htmlFor="chat-full-view-input">
          Question
        </label>
        <textarea
          id="chat-full-view-input"
          className="chat-full-view__input"
          value={message}
          onChange={(event) => setMessage(event.target.value)}
          placeholder="Type your question..."
          disabled={isSubmitting}
        />
        <button
          type="submit"
          className="btn-primary chat-full-view__submit"
          disabled={isSubmitting || message.trim().length === 0}
        >
          {isSubmitting ? "Submitting..." : "Submit"}
        </button>
      </form>

      {error ? <p className="chat-full-view__error">{error}</p> : null}
    </section>
  );
}
