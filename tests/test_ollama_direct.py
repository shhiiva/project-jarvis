import httpx

response = httpx.post(
    "http://localhost:11434/v1/chat/completions",
    json={
        "model": "phi3",
        "messages": [{"role": "user", "content": "Say hello in one sentence."}],
    },
    timeout=60,
)

print("STATUS:", response.status_code)
print("BODY:", response.json())