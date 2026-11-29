# --- Python library ----------------------------------------------------------
import re


# --- my library --------------------------------------------------------------
# =============================================================================
def cat(text: str) -> str:
    cleaned = re.sub(r"^\n|\n$", "", text)
    if not cleaned:
        return ""
    return re.sub(r"^(?:\t+| +(?=\t+))", "", cleaned, flags=re.MULTILINE)
