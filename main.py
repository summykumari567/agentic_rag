from rag_pipeline import agentic_rag_pipeline

# Mock internal knowledge base
internal_docs = {
    "Google AI strategy": "Google focuses on Gemini, DeepMind, and AI infra.",
    "Microsoft AI strategy": "Microsoft integrates AI via OpenAI and Copilot.",
    "future prediction": "AI competition will depend on ecosystem and compute power."
}

query = "Compare the AI strategies of Google and Microsoft and predict who will win by 2027"

result = agentic_rag_pipeline(query, internal_docs)

print("\n=== FINAL OUTPUT ===\n")
print("Answer:\n", result["answer"])
print("\nQuery Type:", result["query_type"])
print("\nSub Queries:", result["sub_queries"])
print("\nSources Used:", result["sources_used"])
print("\nTrace:\n", result["trace"])