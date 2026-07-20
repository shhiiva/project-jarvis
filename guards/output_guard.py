import re


class OutputGuard:


    def __init__(self):

        self.patterns = {


            "Email":
            r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",


            "API Key":
            r"(?i)(api[_-]?key|secret)[=:]\s*[A-Za-z0-9]+",


            "Password":
            r"(?i)(password|passwd|pwd)\s*[:=]\s*\S+",


            "IP Address":
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b"

        }



    def scan(self, response):

        findings = []


        for name, pattern in self.patterns.items():

            if re.search(pattern, response):

                findings.append(name)


        return findings