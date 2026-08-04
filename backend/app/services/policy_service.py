from pathlib import Path


class PolicyService:
    """
    Service responsible for loading the Trendly policy document.
    """

    def __init__(self):
        policy_file = (
            Path(__file__)
            .resolve()
            .parent.parent
            / "data"
            / "trendly_policy.md"
        )

        with open(policy_file, "r", encoding="utf-8") as file:
            self.policy_text = file.read()

    def get_policy(self):
        """
        Return the complete policy document.
        """
        return self.policy_text

    def search_policy(self, keyword: str):
        """
        Simple keyword search.
        Returns matching lines.
        """
        keyword = keyword.lower()

        matches = []

        for line in self.policy_text.splitlines():

            if keyword in line.lower():
                matches.append(line)

        return matches