### Hi, I'm Nalam Karthik

Final-year CSE student at VIT Vellore. I build backend systems that have to stay correct when things fail: money movement, healthcare claims, and the infrastructure around ML and LLMs.

[Portfolio](https://nalamkarthik.vercel.app) · [LinkedIn](https://www.linkedin.com/in/nalam-karthik-a37b34277)

#### Selected projects

| Project | What it does | Result |
|---|---|---|
| [ClaimStream](https://github.com/Nalam-Karthik/claimstream) | Health-insurance claims adjudication on Apache Kafka, recorded exactly once in Postgres | Survives worker crashes, broker kills and duplicate submissions; k6 + xk6-kafka benchmark suite |
| [Ledgerly](https://github.com/Nalam-Karthik/ledgerly) | Double-entry wallet and payments API with idempotency keys and a transactional outbox | 50 concurrent transfers never overdraw; 23k-request load test ends with the ledger balanced |
| [Shiftless](https://github.com/Nalam-Karthik/shiftless) | Zero-downtime Postgres schema changes with Alembic | 0 failed requests vs 17.7% for the naive migration, 1M rows under 300 req/s |
| [Stepwise](https://github.com/Nalam-Karthik/stepwise) | Durable runtime for LLM agents | Crash-safe journaled steps, exactly-once tool calls, approval gates, cost budgets |
| [Relay](https://github.com/Nalam-Karthik/relay) | LLM gateway with an OpenAI-compatible API | 1,400 req/s, p99 150 ms while 15% of upstream calls fail |
| [Multi-Agent GraphRAG](https://github.com/Nalam-Karthik/autonomous-multi-agent-graphrag) | LangGraph agents that build a Neo4j knowledge graph from documents | Hybrid graph + vector (ChromaDB) question answering |

#### Stack

Python · FastAPI · asyncio · PostgreSQL · Apache Kafka · Redis · Neo4j · LangGraph · Docker · k6 · GitHub Actions
