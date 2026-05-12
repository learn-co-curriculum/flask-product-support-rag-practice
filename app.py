"""
Flask API starter for the product support RAG practice.

Complete the TODOs in /api/support-answer by adapting the simplified RAG workflow
from the Technical Lesson.
"""

from __future__ import annotations

from flask import Flask, jsonify, request

from ai_client import generate_response
from product_documents import PRODUCT_DOCUMENTS
from rag_service import build_prompt, retrieve_context, source_metadata


def create_app():
    app = Flask(__name__)

    @app.get("/api/health")
    def health_check():
        return jsonify({"status": "ok"})

    @app.post("/api/support-answer")
    def support_answer():
        """
        Build the product support RAG endpoint.

        TODO:
        1. Read the JSON payload safely.
        2. Get the query from the payload.
        3. Optionally read include_prompt from the payload.
        4. Validate that query is a non-empty string.
        5. Retrieve relevant context from PRODUCT_DOCUMENTS.
        6. Build source metadata from the matches.
        7. Return a safe fallback if no context is found.
        8. Build the prompt.
        9. Call generate_response(prompt).
        10. Return query, answer, and sources as JSON.
        11. If include_prompt is true, include the prompt in the response.
        12. If the model service fails, return a 503 response with a helpful error.
        """
        # Replace this placeholder response with your endpoint implementation.
        return (
            jsonify(
                {
                    "message": "TODO: implement the product support RAG endpoint.",
                    "expected_route": "POST /api/support-answer",
                }
            ),
            501,
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
