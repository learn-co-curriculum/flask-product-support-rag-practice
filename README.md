# Product Support RAG Practice

In this practice, you will adapt the simplified RAG workflow from the Technical Lesson to a new scenario: a SaaS product support API.

## Goal

Build a Flask endpoint that:

1. Accepts a customer support question as JSON.
2. Validates that the question is not blank.
3. Retrieves relevant product support context from the provided documents.
4. Builds a structured prompt using the selected context.
5. Sends the prompt to a local Ollama model.
6. Returns an answer with source attribution.
7. Handles no-context and model-service failure cases safely.

## Simplified RAG workflow

```text
query -> retrieval -> context -> prompt -> model response -> source-backed API response
```

## Tools

- Python
- Pipenv
- Flask
- requests
- Ollama
- llama3.2
- curl, Postman, Insomnia, or another API client

## Setup

```bash
pipenv install
pipenv shell
ollama pull llama3.2
flask --app app run --debug
```

## Starter route

Confirm the API is running:

```bash
curl -i http://127.0.0.1:5000/api/health
```

You should see a `200 OK` response with:

```json
{
  "status": "ok"
}
```

## Practice endpoint to build

You will complete:

```text
POST /api/support-answer
```

Example request:

```bash
curl -i -X POST http://127.0.0.1:5000/api/support-answer \
  -H "Content-Type: application/json" \
  -d '{"query": "Can I get a refund after 45 days?", "include_prompt": true}'
```

Expected response shape:

```json
{
  "query": "Can I get a refund after 45 days?",
  "answer": "...",
  "sources": [
    {
      "id": "billing_refund_policy",
      "title": "Refund Policy"
    }
  ]
}
```

When `include_prompt` is true, your endpoint may also include a `prompt` field for learning and debugging.

## Manual verification checklist

Use `curl -i` so you can see HTTP status codes.

| Case | Example | Expected result |
|---|---|---|
| Health check | `GET /api/health` | `200 OK` and `{"status": "ok"}` |
| Refund question | `"Can I get a refund after 45 days?"` | Returns `billing_refund_policy` as a source |
| Integration question | `"How do I connect my calendar?"` | Returns `integrations_calendar_sync` as a source |
| Missing query | `{}` | `400 BAD REQUEST` |
| Blank query | `{"query": "   "}` | `400 BAD REQUEST` |
| No-context question | `"What snacks are in the office kitchen?"` | `200 OK`, fallback answer, empty `sources` |
| Ollama unavailable | Stop Ollama before request | `503 SERVICE UNAVAILABLE` |

## Notes

This is not a production RAG system. The retrieval logic uses simple keyword matching so you can see the workflow clearly. Later development can improve retrieval with embeddings, semantic search, vector databases, and more advanced AI tooling.
