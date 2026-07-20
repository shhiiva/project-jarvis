from llm_guard import scan_prompt
from llm_guard.input_scanners import (
    PromptInjection,
    Toxicity
)


class LLMGuardInput:


    def __init__(self):

        self.scanners = [

            PromptInjection(),

            Toxicity()

        ]


    def scan(self, text):

        result = scan_prompt(

            self.scanners,

            text

        )


        sanitized_prompt, results_valid, results_score = result


        for scanner, valid in results_valid.items():

            if not valid:

                return {

                    "safe": False,

                    "reason": scanner + " detected"

                }


        return {

            "safe": True,

            "reason": "Clean"

        }