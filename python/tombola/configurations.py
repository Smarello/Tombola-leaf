class Configurations:
    def get_language(self, code: str) -> str:
        if code == "NEA":
            return "Neapolitan"
        elif code == "ENG":
            return "English"
        return None
