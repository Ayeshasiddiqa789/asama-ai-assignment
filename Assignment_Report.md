# ASAMA.AI AI ENGINEERING ASSIGNMENT

Submitted By

Ayesha Siddiqa

---

# Problem 1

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

---

# Problem 2

# Problem 2: Local Linux Hardware Assistant

## Objective

Build a local chatbot that answers hardware-related questions using actual system information rather than guessing.

Example:

User:

Can I add more RAM?

Assistant:

You currently have 16GB RAM.
One slot is free.
Maximum supported RAM is 64GB.

---

## Architecture

User
↓
LLM
↓
Tool Selector
↓
Safe Execution Layer
↓
Linux Commands
↓
Parser
↓
JSON
↓
Response

---

## Tool Calling

Allowed Tools

get_cpu_info

get_memory_info

get_storage_info

get_gpu_info

get_dmi_memory

---

## Safe Execution

Use:

subprocess.run()

with

shell=False

This prevents command injection attacks.

---

## Security

Allowed:

lscpu

lsblk

free

dmidecode

Blocked:

rm -rf /

curl malicious-site

wget unknown-url

---

## Root Permission Handling

Use Scoped Sudo:

user ALL=(ALL) NOPASSWD:
/usr/sbin/dmidecode

The assistant never runs with root privileges.

---

## Anti-Hallucination Strategy

System Prompt:

Only answer using retrieved tool output.

If unavailable:

"I cannot determine this information."

---

## Privacy

Use local LLMs:

- Ollama
- Llama 3.2
- Qwen 2.5

No hardware information leaves the device.

---

## Conclusion

This architecture ensures safety, accuracy, privacy and portability across Linux systems.

---

# Final Conclusion

The submitted solutions focus on security, scalability, accuracy and real-world engineering best practices.

Problem 1 addresses large-scale AI agent collaboration through semantic routing and intelligent notification systems.

Problem 2 addresses secure hardware question answering through tool-calling and strict command execution controls.

These designs are production-oriented and suitable for enterprise deployment.