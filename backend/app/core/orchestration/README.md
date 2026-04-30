# Orchestration layer

This package coordinates multi-step client actions after API request validation.

Expected flow:

1. `app/api/*` validates request and calls a core service.
2. `app/core/services/*` selects the correct orchestration object.
3. `app/core/orchestration/*` gathers required data/context and invokes one or more LLM calls via `app/core/llm/*`.
4. Orchestration returns a typed result to the service.
5. API routes validate/serialize the response model and return it to the client.

Keep this layer focused on orchestration concerns (routing work across tools, data sources, and LLM calls), not transport concerns.
