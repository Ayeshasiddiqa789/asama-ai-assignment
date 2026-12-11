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