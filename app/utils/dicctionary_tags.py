import re

RULES = {
    "security": re.compile(r"\b(auth|login|token)\b", re.IGNORECASE),
    "database": re.compile(r"\b(sql|database|query)\b", re.IGNORECASE),
}
