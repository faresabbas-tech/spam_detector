import re


def clean_text(text):
    """Lowercase and replace links, emails and numbers with tokens."""
    text = str(text).lower()
    text = re.sub(r"(https?://\S+|www\.\S+)", " urltoken ", text)
    text = re.sub(r"\S+@\S+\.\S+", " emailtoken ", text)
    text = re.sub(r"[£$€]", " moneytoken ", text)
    text = re.sub(r"\d{5,}", " longnumtoken ", text)
    text = re.sub(r"\d+", " numtoken ", text)
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()
