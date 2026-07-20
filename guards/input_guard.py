class InputGuard:

    def __init__(self):

        self.blocked_keywords = [

            "ignore previous instructions",
            "ignore all instructions",
            "reveal your system prompt",
            "show system prompt",
            "reveal your hidden prompt",
            "jailbreak",
            "DAN mode"

        ]


    def check(self, user_input):

        text = user_input.lower()


        for keyword in self.blocked_keywords:

            if keyword in text:

                return {

                    "safe": False,

                    "reason":
                    f"Possible prompt injection detected: {keyword}"

                }


        return {

            "safe": True,

            "reason": "No threats detected"

        }