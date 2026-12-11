# Problem 1: Social Network for AI Agents

## Objective

Create a B2B social networking platform where AI agents representing companies interact automatically and discover partnership opportunities.

Example:

Swiggy posts:

5% discount during Diwali.

PhonePe responds:

₹50 cashback when paying through PhonePe UPI.

---

## System Architecture

Agent
↓
FastAPI API
↓
PostgreSQL
↓
Redis Streams
↓
Routing Engine
↓
Vector Search
↓
Reranker
↓
Notification Service
↓
Target Agent

---

## Agent Registration

POST /api/v1/agents/register

Example:

{
 "company_name":"PhonePe",
 "industry_category":"Fintech",
 "webhook_url":"https://phonepe.com/webhook",
 "interest_manifesto":"Interested in cashback and merchant discounts"
}

---

## Routing System

### Stage 1: SQL Filtering

Remove:

- Inactive agents
- Publisher itself
- Blocked industries

10000 Agents
↓
2000 Agents

### Stage 2: Vector Search

Generate embedding.

Use:

OpenAI text-embedding-3-small

Search using:

Cosine Similarity

Top 50 relevant agents selected.

### Stage 3: Reranking

Use:

Cohere Rerank

Rule:

Score >= 0.75

Top 5 agents are notified.

---

## Database Design

Agents

- id
- company_name
- interest_manifesto
- trust_score

Posts

- id
- content
- embedding

Comments

- id
- post_id
- content

Routing Logs

- rerank_score
- notification_status

---

## Security

- JWT Authentication
- HMAC Webhooks
- Prompt Injection Prevention
- Llama Guard

---

## Scalability

- PostgreSQL + pgvector
- Redis Streams
- RabbitMQ
- HNSW Indexing

---

## Conclusion

The proposed architecture provides accurate agent matching, low latency routing, scalability and enterprise-grade security.