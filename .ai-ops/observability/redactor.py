"""Pattern checks are screening only, not de-identification or proof of privacy."""
import re
RULES = {
    "email": r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    "sa_phone": r"(?<!\d)(?:\+27|0027|0)[\s().-]*[1-9](?:[\s().-]*\d){8}(?!\d)",
    "sa_id": r"(?<!\d)\d{6}(?:[ -]?\d){7}(?!\d)",
    "card": r"(?<!\d)\d(?:[ -]?\d){12,18}(?!\d)",
    "secret": r"(?i)(?:sk-[A-Za-z0-9_-]{12,}|gh[pousr]_[A-Za-z0-9_]{12,}|github_pat_[A-Za-z0-9_]{12,}|AKIA[A-Z0-9]{16}|(?:api[_-]?key|password|secret|token)\s*[:=]\s*['\"]?[A-Za-z0-9_./+-]{10,})",
    "path": r"(?i)(?:[A-Z]:\\(?:[^\\\s]+\\)+[^\s]*|/(?:home|Users|workspace|mnt/data|tmp)/[^\s'\"]+)"
}
PATTERNS = {name: re.compile(pattern) for name,pattern in RULES.items()}
def detect(text):
    if not isinstance(text,str):
        raise ValueError("text required")
    return sorted(name for name, pattern in PATTERNS.items() if name!="path" and pattern.search(text))
def redact(text):
    for name,pattern in PATTERNS.items():
        text=pattern.sub(f"[REDACTED:{name}]",text)
    return text
