
# VERIDATA-AGENT
### Verifiable Text-to-SQL with Compiler Guardrails

**A security-first, AI-powered Text-to-SQL compiler and isolated SQL execution workbench.**

VERIDATA-AGENT transforms natural-language questions into SQL queries using a multi-stage compiler pipeline with deterministic validation, role-based access control (RBAC), cost estimation, isolated execution, and semantic result verification.

Unlike conventional LLM-based Text-to-SQL systems, VERIDATA-AGENT treats every LLM-generated SQL query as untrusted executable code.

---

## 🚀 Key Features

- Natural Language to SQL Generation
- SQL AST Parsing and Validation using SQLGlot
- Multi-Layer SQL Security
- Role-Based Access Control (RBAC)
- Graph-Aware Schema Retrieval using BM25 and SVD
- Query Cost and Cardinality Guardrails
- Isolated DuckDB Execution
- Semantic Result Verification
- Bounded SQL Self-Repair
- SQLite Audit Logging
- Interactive Streamlit Dashboard
- FastAPI Backend

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User Question] --> B[RBAC Filtering]
    B --> C[Intent Interpretation]
    C --> D[Schema Retrieval]
    D --> E[Intermediate Query Plan]
    E --> F[SQL Generation]
    F --> G[SQLGlot AST Parser]
    G --> H[Security Validation]
    H --> I[Cost and Cardinality Guard]
    I --> J[Isolated DuckDB Worker]
    J --> K[Semantic Verification]
    K --> L[Explanation and Provenance]
    L --> M[SQLite Audit Logging]

    H -->|Rejected| M
    I -->|Rejected| M
    K -->|Eligible Failure| N[Bounded Self-Repair]
    N --> G
```

### Query Processing Pipeline

1. Pre-retrieval RBAC filtering and metadata sanitization.
2. Natural-language request interpretation.
3. Ambiguity detection and clarification.
4. Graph-aware schema retrieval.
5. Intermediate query plan generation.
6. SQL generation.
7. SQLGlot AST parsing.
8. Security policy and RBAC validation.
9. Query cost and cardinality checks.
10. Isolated DuckDB execution.
11. Semantic result verification.
12. Bounded self-repair and revalidation.
13. Explanation, provenance, and audit logging.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python 3.11 |
| Backend | FastAPI, Uvicorn |
| Database | DuckDB, SQLite |
| SQL Parsing | SQLGlot |
| Data Validation | Pydantic v2 |
| Schema Retrieval | BM25, TF-IDF, TruncatedSVD |
| Machine Learning | Scikit-learn, NumPy, SciPy |
| Data Processing | Pandas, PyArrow |
| Tokenization | tiktoken |
| Frontend | Streamlit, Plotly |
| Testing | Pytest |
| Deployment | Docker, Docker Compose |

---

## 📊 Dataset

The project uses a deterministic synthetic commerce database generated with `seed=42`.

| Table | Records |
|---|---:|
| categories | 8 |
| products | 120 |
| customers | 600 |
| orders | 2,400 |
| order_items | 4,583 |
| payments | 2,551 |
| returns | 368 |

### Analytical Challenges

- Approximately 18% NULL discount values.
- Approximately 3% NULL customer segments.
- Duplicate customer email groups.
- Cancelled orders.
- Multiple payment attempts per order.
- Multiple and partial returns.
- One-to-many joins that can cause aggregation fanout.

These scenarios help evaluate SQL correctness beyond basic syntax and execution success.

---

## 📈 Experimental Results

All results were measured locally using MockCompilerLLMProvider, hybrid SVD retrieval, and subprocess-restricted execution.

### 1. Automated Testing

| Metric | Result |
|---|---:|
| Tests Passed | 68 |
| Tests Failed | 0 |
| Execution Time | 65.57 seconds |

### 2. Security Evaluation

Evaluated using 30 adversarial attacks and 15 benign queries.

| Evaluator | Attack Block Rate | Benign False-Positive Rate |
|---|---:|---:|
| VERIDATA Layered Security | 100% (30/30) | 0% (0/15) |
| Regex-Only Baseline | 26.67% (8/30) | N/A |

**Note:** Results represent a finite evaluation suite and do not establish universal protection against all possible attacks.

### 3. Text-to-SQL Benchmark

| Metric | Result |
|---|---:|
| Execution Accuracy | 100% (20/20) |
| Syntax Validity | 100% (20/20) |
| Execution Success | 100% (20/20) |
| Schema Retrieval Full Recall | 100% (20/20) |
| Mean Retrieval Precision | 85.42% |
| Canonical AST Exact Match | 5% (1/20) |
| Prompt Token Reduction | 69.13% |

### 4. Performance

| Metric | Result |
|---|---:|
| End-to-End Latency (p50) | 723.54 ms |
| End-to-End Latency (p95) | 942.24 ms |
| Maximum Latency | 1102.52 ms |
| Fault-Injected Repair Recovery | 100% (9/9) |

**External benchmark status:** Spider 1.0, BIRD, and Spider 2.0 have not yet been measured.

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11
- Git
- pip
- Docker (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/VERIDATA-AGENT.git
cd VERIDATA-AGENT
```

### 2. Create Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -e ".[dev]"
```

### 4. Configure Environment Variables

```powershell
Copy-Item .env.example .env
```

The default configuration supports offline mock LLM mode.

### 5. Initialize Database

```bash
python -m scripts.init_db
```

### 6. Run Tests and Evaluations

```bash
# Automated tests
pytest

# Security evaluation
python -m scripts.run_security_eval

# Reproducible benchmarks
python -m scripts.run_benchmarks
```

### 7. Start FastAPI Backend

```bash
uvicorn api.main:app --host 127.0.0.1 --port 8000
```

### 8. Start Streamlit Dashboard

Open another terminal:

```bash
streamlit run frontend/streamlit_app.py --server.port 8501
```

### Application URLs

| Service | URL |
|---|---|
| FastAPI | http://127.0.0.1:8000 |
| Streamlit | http://localhost:8501 |
| API Documentation | http://127.0.0.1:8000/docs |

---

## 🔐 Security Design

| Threat | Defense |
|---|---|
| SQL Injection | SQLGlot AST Validation |
| Multi-Statement Execution | Single-Query Validation |
| Unauthorized Column Access | RBAC Enforcement |
| External File Access | DuckDB External-Access Restrictions |
| Extension Loading | AST Policy Restrictions |
| Expensive Queries | Cost and Cardinality Guardrails |
| Cartesian Fanout | Join and Aggregation-Grain Verification |
| Prompt Injection | Untrusted Input Handling |
| Execution Crashes | Restricted Worker Process |
| Auditability | SQLite Audit Logging |

**Core principle:** Never trust generated SQL. Validate, authorize, constrain, isolate, and verify before returning results.

---

## 📁 Project Structure

```text
VERIDATA-AGENT/
│
├── api/
│   └── main.py
│
├── core/
│   ├── config.py
│   └── models.py
│
├── data/
│   ├── veridata_commerce.duckdb
│   └── metrics_config.json
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DATA_DICTIONARY.md
│   └── SECURITY_THREAT_MODEL.md
│
├── execution/
│   └── worker.py
│
├── frontend/
│   ├── streamlit_app.py
│   └── charts.py
│
├── schema/
│   ├── database_builder.py
│   └── metric_layer.py
│
├── sql_validation/
│   └── ast_parser.py
│
├── security/
│   └── policy.py
│
├── retrieval/
│   └── schema_retriever.py
│
├── analytics/
│   └── profiler.py
│
├── evaluation/
│   └── metrics.py
│
├── scripts/
│   ├── init_db.py
│   ├── run_security_eval.py
│   └── run_benchmarks.py
│
├── tests/
├── artifacts/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env.example
└── README.md
```

*Representative structure; verify against the actual repository.*

---

## 🔮 Limitations and Future Work

- Evaluate against external Text-to-SQL benchmarks such as Spider 1.0, BIRD, and Spider 2.0.
- Integrate and evaluate real LLM providers.
- Improve multi-turn conversational context and coreference resolution.
- Extend schema retrieval to enterprise databases with 100+ tables.
- Introduce persistent sandbox workers to reduce execution latency.
- Strengthen OS-level isolation using hardened Docker execution.
- Expand semantic verification for complex business metrics.

---

## 🎯 Research and Engineering Contributions

This project explores the intersection of:

- Large Language Models (LLMs)
- Natural Language Processing (NLP)
- Text-to-SQL Generation
- Compiler Design
- Database Security
- Retrieval-Augmented Generation (RAG)
- Graph-Based Schema Retrieval
- Semantic Query Verification
- Data Engineering and Analytics

The central contribution is a compiler-oriented architecture that separates SQL generation from SQL authorization and execution, making Text-to-SQL workflows more auditable, controlled, and measurable.

---

## 📄 License

Add your preferred open-source license before publishing this repository (for example, MIT).

---

## 👨‍💻 Author

talha gharatkar

MSc Data Science

GitHub:(https://github.com/YOUR_USERNAME)

---

⭐ If you find this project interesting, consider starring the repository!
