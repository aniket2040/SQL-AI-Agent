import re


class SQLCleaner:

    @staticmethod
    def clean(
        text: str
    ) -> str:

        patterns = [
            r"(SELECT[\s\S]*)",
            r"(WITH[\s\S]*)"
        ]

        for pattern in patterns:

            match = re.search(
                pattern,
                text,
                re.IGNORECASE
            )

            if match:
                return match.group(1).strip()

        return text.strip()