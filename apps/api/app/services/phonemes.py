"""Grapheme-to-phoneme proxy for speaking practice.

This is not a trained acoustic phoneme ASR. It turns letters into a small
English-like phone set so coverage of prompt keywords can be measured.
"""

from __future__ import annotations

import re

STOP = {
    "a",
    "an",
    "and",
    "are",
    "as",
    "at",
    "be",
    "been",
    "by",
    "do",
    "for",
    "from",
    "had",
    "has",
    "have",
    "how",
    "i",
    "if",
    "in",
    "is",
    "it",
    "let",
    "me",
    "my",
    "of",
    "on",
    "or",
    "our",
    "say",
    "should",
    "talk",
    "the",
    "this",
    "to",
    "was",
    "we",
    "what",
    "when",
    "where",
    "which",
    "who",
    "why",
    "with",
    "would",
    "you",
    "your",
}

DIGRAPHS: list[tuple[str, list[str]]] = [
    ("ough", ["AO", "F"]),
    ("eigh", ["EY"]),
    ("tion", ["SH", "AH", "N"]),
    ("sion", ["ZH", "AH", "N"]),
    ("tch", ["CH"]),
    ("dge", ["JH"]),
    ("shr", ["SH", "R"]),
    ("thr", ["TH", "R"]),
    ("sch", ["S", "K"]),
    ("igh", ["AY"]),
    ("ear", ["IH", "R"]),
    ("eer", ["IH", "R"]),
    ("air", ["EH", "R"]),
    ("are", ["EH", "R"]),
    ("oor", ["AO", "R"]),
    ("our", ["AW", "ER"]),
    ("ow", ["AW"]),
    ("ou", ["AW"]),
    ("oi", ["OY"]),
    ("oy", ["OY"]),
    ("ai", ["EY"]),
    ("ay", ["EY"]),
    ("ee", ["IY"]),
    ("ea", ["IY"]),
    ("oo", ["UW"]),
    ("oa", ["OW"]),
    ("au", ["AO"]),
    ("aw", ["AO"]),
    ("ar", ["AA", "R"]),
    ("er", ["ER"]),
    ("ir", ["ER"]),
    ("ur", ["ER"]),
    ("or", ["AO", "R"]),
    ("ng", ["NG"]),
    ("nk", ["NG", "K"]),
    ("th", ["TH"]),
    ("sh", ["SH"]),
    ("ch", ["CH"]),
    ("ph", ["F"]),
    ("wh", ["W"]),
    ("ck", ["K"]),
    ("qu", ["K", "W"]),
    ("kn", ["N"]),
    ("wr", ["R"]),
    ("mb", ["M"]),
]

SINGLE = {
    "a": ["AE"],
    "e": ["EH"],
    "i": ["IH"],
    "o": ["AA"],
    "u": ["AH"],
    "y": ["IY"],
    "b": ["B"],
    "c": ["K"],
    "d": ["D"],
    "f": ["F"],
    "g": ["G"],
    "h": ["HH"],
    "j": ["JH"],
    "k": ["K"],
    "l": ["L"],
    "m": ["M"],
    "n": ["N"],
    "p": ["P"],
    "q": ["K"],
    "r": ["R"],
    "s": ["S"],
    "t": ["T"],
    "v": ["V"],
    "w": ["W"],
    "x": ["K", "S"],
    "z": ["Z"],
}


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z']+", (text or "").lower())


def word_to_phones(word: str) -> list[str]:
    token = re.sub(r"[^a-z]", "", (word or "").lower())
    if not token:
        return []
    if token.endswith("ing") and len(token) > 4:
        return word_to_phones(token[:-3]) + ["IH", "NG"]
    if token.endswith("ed") and len(token) > 3:
        return word_to_phones(token[:-2]) + ["T"]
    phones: list[str] = []
    i = 0
    while i < len(token):
        hit = None
        for grapheme, mapped in DIGRAPHS:
            if token.startswith(grapheme, i):
                hit = (len(grapheme), mapped)
                break
        if hit:
            phones.extend(hit[1])
            i += hit[0]
            continue
        phones.extend(SINGLE.get(token[i], [token[i].upper()]))
        i += 1
    return phones


def phoneme_coverage(transcript: str, prompt: str) -> dict[str, float | int | str | list[str]]:
    expected = [word for word in tokenize(prompt) if word not in STOP and len(word) > 2][:28]
    heard = [word for word in tokenize(transcript) if len(word) > 1]
    got: set[str] = set()
    for word in heard:
        got.update(word_to_phones(word))
    need: list[str] = []
    missing_words: list[str] = []
    for word in expected:
        phones = word_to_phones(word)
        need.extend(phones)
        if phones and not set(phones) <= got:
            missing_words.append(word)
    matched = sum(1 for phone in need if phone in got)
    coverage = matched / len(need) if need else 0.0
    return {
        "phone_coverage": round(coverage, 3),
        "expected_phone_count": len(need),
        "matched_phone_count": matched,
        "missing_prompt_words": missing_words[:8],
        "method": "grapheme_to_phoneme_proxy",
    }
