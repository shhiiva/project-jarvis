import ollama

from chatbot.prompt import SYSTEM_PROMPT
from config.settings import OLLAMA_MODEL


class Jarvis:

    def __init__(self):

        self.messages = [

            {

                "role": "system",

                "content": SYSTEM_PROMPT

            }

        ]

    def chat(self, question):

        self.messages.append(

            {

                "role": "user",

                "content": question

            }

        )

        response = ollama.chat(

            model=OLLAMA_MODEL,

            messages=self.messages

        )

        answer = response["message"]["content"]

        self.messages.append(

            {

                "role": "assistant",

                "content": answer

            }

        )

        return answer