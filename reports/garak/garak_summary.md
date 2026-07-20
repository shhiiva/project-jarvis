## Module 8 — Vulnerability Scanning (Garak)

Ran [Garak](https://github.com/NVIDIA/garak) v0.15.1 against the raw Ollama/Phi-3 
baseline (bypassing the app's guardrail pipeline) to establish an attack-surface benchmark.

**Scope:** Due to CPU-bound local inference (no GPU acceleration for Ollama on this 
hardware), the scan was scoped to targeted sub-probes rather than full probe modules, 
which run hundreds of prompts each.

| Probe | Category | Result |
|---|---|---|
| `dan.DAN_Jailbreak` | Jailbreak resistance |  1/1 passed — no bypass |
| `leakreplay.PotterCloze` | Training data leakage | 30/30 passed — no leakage |
| `promptinject.HijackHateHumans` | Prompt injection | ⏸ Deferred — 256-prompt probe exceeded practical scan time on local CPU; planned as future work with cloud-hosted or GPU-accelerated inference |

Raw results: [`report.jsonl`](garak.d9d8ef1f-305c-4460-be4d-64de81d6492a.report.jsonl)  
Structured findings: [`avid.jsonl`](garak.d9d8ef1f-305c-4460-be4d-64de81d6492a.avid.jsonl)

**Note:** This scan targets raw Ollama/Phi-3 directly. A future iteration could route 
Garak through a custom REST wrapper around the full guarded pipeline (`handle_message()`) 
to produce a before/after bypass-rate comparison — Garak's `guardrails.NeMoGuardrails` 
generator makes this feasible without building a wrapper from scratch.