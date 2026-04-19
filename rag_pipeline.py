from typing import List, Dict
import random

# ------------------------------
# 1. Query Classifier
# ------------------------------
def classify_query(query: str) -> str:
    if "compare" in query.lower():
        return "comparison"
    elif "summarize" in query.lower():
        return "summarization"
    elif "and" in query.lower():
        return "multi-hop"
    else:
        return "simple"


# ------------------------------
# 2. Query Decomposition
# ------------------------------
def decompose_query(query: str, query_type: str) -> List[str]:
    if query_type == "comparison":
        return ["Google AI strategy", "Microsoft AI strategy", "future prediction"]
    elif query_type == "multi-hop":
        return query.split(" and ")
    else:
        return [query]


# ------------------------------
# 3. Dummy Retriever (Internal Docs)
# ------------------------------
def retrieve_docs(sub_query: str, internal_docs: Dict) -> Dict:
    # simulate retrieval with relevance score
    return {
        "query": sub_query,
        "content": internal_docs.get(sub_query, "No data found"),
        "score": round(random.uniform(0.3, 0.9), 2)
    }


# ------------------------------
# 4. Corrective RAG (CRAG)
# ------------------------------
def validate_retrieval(results: List[Dict]) -> (List[Dict], bool):
    valid = []
    fallback_needed = False

    for r in results:
        if r["score"] < 0.5:
            fallback_needed = True
        else:
            valid.append(r)

    return valid, fallback_needed


# ------------------------------
# 5. Web Search Fallback (Mock)
# ------------------------------
def web_search(sub_queries: List[str]) -> List[Dict]:
    return [{"query": q, "content": f"Web result for {q}"} for q in sub_queries]


# ------------------------------
# 6. Final Synthesis
# ------------------------------
def synthesize(results: List[Dict]) -> str:
    answer = ""
    for r in results:
        answer += f"{r['query']} → {r['content']}\n"
    return answer


# ------------------------------
# Main Pipeline
# ------------------------------
def agentic_rag_pipeline(query: str, internal_docs: Dict):
    trace = {}

    # Step 1: classify
    query_type = classify_query(query)
    trace["query_type"] = query_type

    # Step 2: decompose
    sub_queries = decompose_query(query, query_type)
    trace["sub_queries"] = sub_queries

    # Step 3: retrieve
    retrieval_results = [retrieve_docs(q, internal_docs) for q in sub_queries]
    trace["retrieval"] = retrieval_results

    # Step 4: validate
    valid_results, fallback = validate_retrieval(retrieval_results)
    trace["fallback_triggered"] = fallback

    # Step 5: fallback if needed
    if fallback:
        web_results = web_search(sub_queries)
        trace["web_results"] = web_results
        final_results = web_results
        sources = "web + internal"
    else:
        final_results = valid_results
        sources = "internal"

    # Step 6: synthesize
    answer = synthesize(final_results)

    return {
        "answer": answer,
        "query_type": query_type,
        "sub_queries": sub_queries,
        "trace": trace,
        "sources_used": sources
    }