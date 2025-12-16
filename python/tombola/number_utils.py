class NumberUtils:
    @staticmethod
    def get_total_numbers_extracted(extracted: list, language: str):
        if language == "English":
            print(f"Numbers extracted till now: {len(extracted)}")
        if language == "Neapolitan":
            print(f"Nummeri ca' so usciti: {len(extracted)}")
