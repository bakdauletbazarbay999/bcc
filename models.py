from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class Payment:
    """
    Әрбір жеке транзакцияның (төлемнің) моделі
    """
    date: str               # Төлем күні (мысалы: 12.03.2024)
    amount: float           # Сомасы (сан түрінде)
    currency: str           # Валюта (KZT, USD т.б.)
    type: str               # Төлем түрі (income - кіріс, expense - шығыс)
    merchant: str           # Төлем мақсаты немесе дүкен атауы
    bank: str               # Банк атауы (Forte, BCC, Halyk)
    correspondent: Optional[str] = None  # Ақша жіберуші немесе алушы
    iin_bin: Optional[str] = None        # Контрагенттің ИИН/БИН-і

@dataclass
class ParseError:
    """
    Парсинг кезінде кеткен қателерді сақтау үшін
    """
    row: int                # Қай жолда қате кетті
    message: str            # Қате туралы хабарлама
    column: int = -1        # Қай бағанда (міндетті емес)
    rawValue: str = ""      # Қате кеткен жолдың түпнұсқа мәтіні

@dataclass
class ParseResult:
    """
    Парсер жұмысының жалпы нәтижесі
    """
    payments: List[Payment] = field(default_factory=list)
    errors: List[ParseError] = field(default_factory=list)