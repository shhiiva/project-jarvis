# Project J.A.R.V.I.S. — Secure Local AI Assistant

A multi-layered security pipeline for local LLMs, built around Ollama + Phi-3, 
combining custom guardrails, LLM Guard, NeMo Guardrails, observability, and 
adversarial vulnerability scanning.

## Why this project
[2-3 sentences: what problem this solves — e.g. "Local LLMs lack the safety 
infrastructure of hosted APIs. This project builds and tests a defense-in-depth 
pipeline entirely on local, offline-capable infrastructure."]

## Architecture

[Diagram — see Step 2]

## Modules
| # | Module | What it does |
|---|--------|---------------|
| 1 | Core chatbot | Ollama + Phi-3 base integration |
| 2 | Input Guard | Custom deterministic keyword/pattern filtering |
| 3 | LLM Guard | Prompt injection / jailbreak detection library |
| 4 | Output Guard | Response-side safety scanning |
| 5 | (whatever 5 was) | ... |
| 6 | NeMo Guardrails | Self-check semantic input/output rails |
| 7 | Langfuse Tracing | Per-turn observability, latency, blocked-layer analytics |
| 8 | Garak Scanning | Adversarial vulnerability testing (jailbreak, leakage, injection) |
| 9 | Portfolio packaging | This file |

## Key engineering decisions
- Chose self-check rails over Colang dialog flows — small local models 
  can't reliably follow multi-step intent classification
- Scoped Garak scans to targeted sub-probes — CPU-bound inference makes 
  full probe modules impractical locally
- Chose Langfuse Cloud over self-hosting — avoids Postgres/ClickHouse/Redis 
  overhead on constrained hardware for a portfolio-scale project

## Setup
[env vars, ollama pull phi3, pip install -r requirements.txt, python app.py]

## Security scan results
See [`reports/garak/garak_summary.md`](reports/garak/garak_summary.md)