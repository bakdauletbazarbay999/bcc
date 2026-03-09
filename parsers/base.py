import re

class Parser:
    def clean_amount(self, amount_str: str) -> str:
        # "1 250,50" -> "1250.50" түріне келтіру
        if not amount_str: return "0"
        cleaned = amount_str.replace(" ", "").replace("\xa0", "").replace(",", ".")
        return cleaned if cleaned else "0"

    def can_parse(self, file_bytes: bytes) -> bool:
        raise NotImplementedError

    def parse(self, file_bytes: bytes):
        raise NotImplementedError