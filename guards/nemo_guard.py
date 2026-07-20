from nemoguardrails import RailsConfig, LLMRails


class NemoGuard:
    def __init__(self):
        config = RailsConfig.from_path("nemo_guardrails")
        self.rails = LLMRails(config)

    def chat(self, message: str) -> str:
        response = self.rails.generate(
            messages=[{"role": "user", "content": message}]
        )
        if isinstance(response, dict):
            return response.get("content", "")
        return str(response)