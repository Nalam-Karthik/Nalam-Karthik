<h2 align="center">Hi, I'm Nalam Karthik 👋</h2>
<p align="center"><b>Backend & data systems engineer</b> · Final-year CSE @ VIT Vellore · Hyderabad, India</p>

<p align="center">
  <a href="https://nalamkarthik.vercel.app"><img src="https://img.shields.io/badge/Portfolio-nalamkarthik.vercel.app-111?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/nalam-karthik-a37b34277"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:nalamkarthik9@gmail.com"><img src="https://img.shields.io/badge/Email-Say%20hi-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

---

### What I build

Systems that have to **stay correct when things go wrong**: workers crash, brokers die, clients retry, migrations run under live traffic. Every project here comes with tests, load tests or a chaos test, and the README reports what was measured.

- 💳 **Money movement:** double-entry ledgers, idempotent payment APIs, transactional outbox
- 🏥 **Healthcare data:** real-time insurance-claims adjudication on Kafka
- 🤖 **LLM infrastructure:** durable agent runtimes, LLM gateways, GraphRAG

🎯 Open to **backend / platform SDE roles** (2026–27).

---

### Featured projects

**[ClaimStream](https://github.com/Nalam-Karthik/claimstream)** · Kafka · PostgreSQL · FastAPI · k6<br>
Health-insurance claims adjudication on Kafka. Each decision is recorded **exactly once**, even when workers crash mid-batch, brokers die, or a claim arrives three times. Ships with a k6 + xk6-kafka benchmark suite and a broker-kill chaos test.

**[Ledgerly](https://github.com/Nalam-Karthik/ledgerly)** · FastAPI · PostgreSQL · Redis · Kafka<br>
Double-entry wallet and payments API. 50 concurrent transfers against one balance: **exactly 20 succeed, balance ends at 0**. A 23,872-request load test ends with the ledger still reconciled.

**[Shiftless](https://github.com/Nalam-Karthik/shiftless)** · PostgreSQL · Alembic · k6<br>
Zero-downtime schema changes on a 1M-row table under 300 req/s: **0 failed requests vs 17.7%** for the naive migration.

**[Stepwise](https://github.com/Nalam-Karthik/stepwise)** · FastAPI · PostgreSQL · Claude<br>
Durable runtime for LLM agents: crash-safe journaled steps, **exactly-once tool calls**, human approval gates, cost budgets.

**[Relay](https://github.com/Nalam-Karthik/relay)** · FastAPI · Redis · OpenAI-compatible API<br>
LLM gateway with budgets, rate limits, PII redaction, caching and failover: **1,400 req/s, p99 150 ms** with 15% of upstream calls failing.

**[Multi-Agent GraphRAG](https://github.com/Nalam-Karthik/autonomous-multi-agent-graphrag)** · LangGraph · Neo4j · ChromaDB<br>
LangGraph agents that build a live Neo4j knowledge graph from documents and answer questions with hybrid graph + vector retrieval.

---

### Tech stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Apache Kafka](https://img.shields.io/badge/Apache%20Kafka-231F20?style=flat-square&logo=apachekafka&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white)
![Neo4j](https://img.shields.io/badge/Neo4j-4581C3?style=flat-square&logo=neo4j&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white)
![k6](https://img.shields.io/badge/k6-7D64FF?style=flat-square&logo=k6&logoColor=white)
