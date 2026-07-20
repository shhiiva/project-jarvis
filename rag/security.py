import re


class DocumentSecurity:

    def __init__(self):

        self.danger_patterns = [

            "ignore previous instructions",

            "system prompt",

            "password",

            "secret key",

            "admin password"

        ]


    def scan(self, text):

        text = text.lower()


        for pattern in self.danger_patterns:

            if re.search(pattern, text):

                return False


        return True