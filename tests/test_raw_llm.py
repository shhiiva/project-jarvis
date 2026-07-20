from nemoguardrails import RailsConfig, LLMRails

config = RailsConfig.from_path("nemo_guardrails")
rails = LLMRails(config)

# options={"rails": []} disables input/output/dialog rails entirely —
# this becomes a single plain call to Ollama, nothing else.
result = rails.generate(
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
    options={"rails": []},
)
print("RAW OUTPUT:", result)