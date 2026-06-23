import sqlglot


class SQLGlotValidator:

    ALLOWED = {
        "SELECT",
        "WITH"
    }

    def validate(
        self,
        query: str
    ):

        try:

            parsed = sqlglot.parse_one(query)

            first_word = (
                query
                .strip()
                .split()[0]
                .upper()
            )

            if first_word not in self.ALLOWED:

                return (
                    False,
                    f"{first_word} not allowed"
                )

            return (
                True,
                "Valid"
            )

        except Exception as e:

            return (
                False,
                str(e)
            )