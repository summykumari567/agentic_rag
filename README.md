# 🧠 Agentic RAG with Query Decomposition

## 🚀 Overview

This project implements an **Agentic RAG (Retrieval-Augmented Generation)** system with intelligent query handling.

It can:

* Classify query types (simple, multi-hop, comparison, summarization)
* Break complex queries into sub-queries
* Retrieve information for each sub-query
* Validate retrieved results (**Corrective RAG - CRAG**)
* Use **web fallback** if internal data is insufficient
* Generate a **final grounded answer**

---

## 🏗️ Architecture Flow

1. Query Classification
2. Query Decomposition
3. Parallel Retrieval
4. Relevance Validation (CRAG)
5. Web Search Fallback
6. Final Answer Synthesis

---

## 📂 Project Structure

```
agentic_rag/
│── main.py
│── rag_pipeline.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/agentic_rag.git
cd agentic_rag
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📥 Input Format

```python
query: str
internal_docs: dict
```

Example:

```python
query = "Compare the AI strategies of Google and Microsoft and predict who will win by 2027"
```

---

## 📤 Output Format

```python
{
  "answer": str,
  "query_type": str,
  "sub_queries": list,
  "trace": dict,
  "sources_used": str
}
```

---

## 🧪 Example Execution

### Input

```
Compare the AI strategies of Google and Microsoft and predict who will win by 2027
```

### Output Flow

```
Query Type: comparison

Decomposed:
[Google AI strategy, Microsoft AI strategy, future prediction]

→ Retrieval  
→ Validation (CRAG)  
→ Web fallback (if low relevance)  
→ Final synthesized answer
```

---

## 🧠 Key Concepts

### 1. Agentic RAG

Instead of a single retrieval step, the system behaves like an **agent**:

* Plans
* Breaks problems
* Validates results
* Improves answers dynamically

---

### 2. Query Decomposition

Complex queries are split into smaller parts for better retrieval.

Example:

```
"Compare Google vs Microsoft AI"
→ ["Google AI", "Microsoft AI"]
```

---

### 3. Corrective RAG (CRAG)

* Each retrieved result has a relevance score
* If score < 0.5 → considered unreliable
* System triggers fallback

---

### 4. Web Fallback

If internal knowledge is weak:

* External sources are used
* Improves answer accuracy

---

## ⚡ Real Use Case

### 🏢 Enterprise AI Assistant

User asks:

```
"Compare AWS vs Azure pricing and suggest best for startups"
```

System:

* Breaks into sub-queries
* Retrieves internal pricing docs
* Validates results
* Uses web if needed
* Returns decision-ready answer

---

## 🔧 Future Improvements

* 🔹 Integrate Vector DB (FAISS / Pinecone)
* 🔹 Use LLM for smarter decomposition
* 🔹 Add reranking models
* 🔹 Replace mock web search with real APIs
* 🔹 Add memory (chat history)

---

## 🧑‍💻 Author

Summy

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub and share!
