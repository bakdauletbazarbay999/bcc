from typing import List
from parsers.base import Parser
from parsers.bcc import BccPdfParser
from models import ParseResult


class StatementProcessor:

    def __init__(self):
        # Барлық банк парсерлері
        self.parsers: List[Parser] = [
            BccPdfParser(),
        ]

    def process_file(self, file_path: str) -> ParseResult:

        with open(file_path, "rb") as f:
            file_bytes = f.read()

        # Қай парсер сәйкес келетінін тексеру
        for parser in self.parsers:
            if parser.can_parse(file_bytes):
                return parser.parse(file_bytes)

        # Егер ешбір парсер сәйкес келмесе
        result = ParseResult()
        result.errors.append(
            Exception("Файлды танитын парсер табылмады")
        )

        return result