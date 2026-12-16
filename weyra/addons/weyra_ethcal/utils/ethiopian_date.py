"""Ethiopian calendar conversion (pure Python, no Odoo imports).

Dates are always STORED as Gregorian in the database and converted only for
display or input. The algorithm uses the Julian Day Number (JDN).
"""

from datetime import date

ETHIOPIC_EPOCH_JDN = 1723856
GREGORIAN_ORDINAL_TO_JDN = 1721425  # date.toordinal() + this = JDN

MONTHS_AM = ["መስከረም", "ጥቅምት", "ኅዳር", "ታኅሣሥ", "ጥር", "የካቲት", "መጋቢት", "ሚያዝያ", "ግንቦት", "ሰኔ", "ሐምሌ", "ነሐሴ", "ጳጉሜን"]
MONTHS_EN = [
    "Meskerem", "Tikimt", "Hidar", "Tahsas", "Tir", "Yekatit", "Megabit",
    "Miazia", "Ginbot", "Sene", "Hamle", "Nehase", "Pagume",
]  # fmt: skip


def is_leap(year: int) -> bool:
    """Ethiopian leap year: Pagume has 6 days when year % 4 == 3."""
    return year % 4 == 3


def days_in_month(year: int, month: int) -> int:
    if not 1 <= month <= 13:
        raise ValueError(f"Invalid Ethiopian month: {month}")
    if month < 13:
        return 30
    return 6 if is_leap(year) else 5


def to_ethiopian(d: date) -> tuple[int, int, int]:
    """Gregorian date -> (year, month, day) in the Ethiopian calendar."""
    jdn = d.toordinal() + GREGORIAN_ORDINAL_TO_JDN
    r = (jdn - ETHIOPIC_EPOCH_JDN) % 1461
    n = r % 365 + 365 * (r // 1460)
    year = 4 * ((jdn - ETHIOPIC_EPOCH_JDN) // 1461) + r // 365 - r // 1460
    return year, n // 30 + 1, n % 30 + 1


def to_gregorian(year: int, month: int, day: int) -> date:
    """Ethiopian (year, month, day) -> Gregorian date. Raises ValueError if invalid."""
    if not 1 <= day <= days_in_month(year, month):
        raise ValueError(f"Invalid Ethiopian date: {year}-{month}-{day}")
    jdn = ETHIOPIC_EPOCH_JDN + 365 * year + year // 4 + 30 * month + day - 31
    return date.fromordinal(jdn - GREGORIAN_ORDINAL_TO_JDN)


def new_year(year: int) -> date:
    """Gregorian date of Meskerem 1 (Ethiopian New Year) of the given E.C. year."""
    return to_gregorian(year, 1, 1)


def format_ethiopian(d: date | None, lang: str = "en") -> str:
    """Format as 'Tahsas 7, 2019' (en) or Amharic month name (am). Empty string if no date."""
    if not d:
        return ""
    year, month, day = to_ethiopian(d)
    names = MONTHS_AM if lang == "am" else MONTHS_EN
    return f"{names[month - 1]} {day}, {year}"
