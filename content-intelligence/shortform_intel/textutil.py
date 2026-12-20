"""Small text heuristics shared by the analysers (no external dependencies).

Every pattern list here is a heuristic [H]. They flag things for a human (or an LLM) to look
at; they do not judge content on their own.
"""

from __future__ import annotations

import re
from difflib import SequenceMatcher
from typing import Iterable, List, Sequence, Tuple

WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’%-]*")
SENTENCE_RE = re.compile(r"(?<=[.!?…])\s+|\n+")

NUMBER_WORDS = {
    "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty", "hundred",
    "thousand", "million", "billion", "half", "double", "triple", "first", "second", "third",
}

GREETING_PATTERNS = (
    r"^(hey|hi|hello|yo|what'?s up)\b",
    r"^(hey|hi|hello) (guys|everyone|everybody|y'?all|friends|there)",
    r"\bwelcome (back )?to (my|the|our) (channel|video|page)",
    r"^welcome back\b",
    r"^in (this|today'?s) video\b",
    r"^today,? (i'?m|we'?re|i am|we are) (going to|gonna)\b",
    r"^so,? (today|basically|um|uh)\b",
    r"^before (we|i) (start|begin|get into)",
    r"^(let me|i want to|i'?m going to) (tell|talk|show) (you )?(about|a little)",
    r"^don'?t forget to\b",
    r"^(um|uh|okay so|ok so|alright so|so yeah)\b",
)

CTA_PATTERNS = (
    r"\bfollow (me|for|us)\b",
    r"\bsubscribe\b",
    r"\blike (and|&) (subscribe|follow|share)\b",
    r"\bsmash (that|the) like\b",
    r"\blink in (my |the )?bio\b",
    r"\bcomment (below|down below)\b",
    r"\bshare this with\b",
    r"\bturn on (post )?notifications\b",
    r"\bcheck out my\b",
)

FILLER_PATTERNS = (
    r"\bbasically\b",
    r"\bactually\b",
    r"\bliterally\b",
    r"\byou know\b",
    r"\bkind of\b",
    r"\bsort of\b",
    r"\bi mean\b",
    r"\bso yeah\b",
    r"\bum+\b",
    r"\buh+\b",
    r"\bjust\b",
    r"\breally\b",
    r"\bvery\b",
    r"\bin order to\b",
    r"\bat the end of the day\b",
    r"\bit is what it is\b",
)

HEDGE_PATTERNS = (
    r"\bi think\b",
    r"\bmaybe\b",
    r"\bperhaps\b",
    r"\bi guess\b",
    r"\bprobably\b",
    r"\bkind of\b",
    r"\bsort of\b",
    r"\bit might\b",
)

#: Words that tend to signal a turn, contrast or surprise.
CONTRAST_WORDS = (
    "but", "instead", "actually", "wrong", "never", "stop", "don't", "nobody", "secret",
    "mistake", "myth", "truth", "real", "why", "how", "until", "except", "turns", "weird",
    "strange", "nothing", "everyone", "worst", "best", "only", "without", "not", "isn't",
    "no", "wasn't", "can't", "won't", "vs", "versus", "instead", "despite", "even",
)

#: Phrases that usually open or renew a loop (a question the video promises to answer).
LOOP_CUE_PATTERNS = (
    r"\?\s*$",
    r"\bhere'?s (why|how|what|the (thing|catch|twist|problem))\b",
    r"\bthe reason (is|why)\b",
    r"\bbut (that'?s|this is) not (the|even the)\b",
    r"\bwait (until|till|for)\b",
    r"\bby the end\b",
    r"\byou'?ll see\b",
    r"\bi'?ll show you\b",
    r"\bremember (that|this)\b",
    r"\b(and|but) then\b",
    r"\bwhat happened next\b",
    r"\bthe (strange|weird|crazy|surprising) part\b",
    r"\bnumber one (is|will)\b",
    r"\bbut first\b",
    r"\bkeep watching\b",
    r"\bthere'?s a catch\b",
)

#: Phrases that usually deliver a payoff.
PAYOFF_CUE_PATTERNS = (
    r"\bthe answer (is|was)\b",
    r"\bturns out\b",
    r"\bthat'?s (why|how|because)\b",
    r"\bit'?s because\b",
    r"\bthe (result|secret|trick|reason|truth) (is|was)\b",
    r"\bfinally\b",
    r"\bso (now )?you know\b",
    r"\band (it|that) worked\b",
    r"\bhere it is\b",
    r"\bthe winner (is|was)\b",
    r"\bin the end\b",
    r"\bwhich means\b",
)


def words(text: str) -> List[str]:
    return WORD_RE.findall(text or "")


def word_count(text: str) -> int:
    return len(words(text))


def sentences(text: str) -> List[str]:
    parts = [p.strip() for p in SENTENCE_RE.split(text or "")]
    return [p for p in parts if p and word_count(p) > 0]


def _matches(text: str, patterns: Iterable[str]) -> List[str]:
    lowered = (text or "").lower().strip()
    found = []
    for pattern in patterns:
        match = re.search(pattern, lowered)
        if match:
            found.append(match.group(0).strip())
    return found


def is_greeting(text: str) -> bool:
    return bool(_matches(text, GREETING_PATTERNS))


def cta_phrases(text: str) -> List[str]:
    return _matches(text, CTA_PATTERNS)


def filler_phrases(text: str) -> List[str]:
    lowered = (text or "").lower()
    found: List[str] = []
    for pattern in FILLER_PATTERNS:
        found += [m.group(0) for m in re.finditer(pattern, lowered)]
    return found


def hedges(text: str) -> List[str]:
    return _matches(text, HEDGE_PATTERNS)


def has_loop_cue(text: str) -> bool:
    return bool(_matches(text, LOOP_CUE_PATTERNS))


def has_payoff_cue(text: str) -> bool:
    return bool(_matches(text, PAYOFF_CUE_PATTERNS))


def numbers(text: str) -> List[str]:
    tokens = words(text)
    return [t for t in tokens if re.search(r"\d", t) or t.lower() in NUMBER_WORDS]


def proper_nouns(text: str) -> List[str]:
    """Capitalised words that are not sentence-initial (rough named-entity proxy)."""
    found = []
    for sentence in sentences(text):
        tokens = words(sentence)
        for token in tokens[1:]:
            if token[:1].isupper() and token.upper() != token:
                found.append(token)
    return found


def syllables(word: str) -> int:
    word = word.lower().strip("'’")
    if not word:
        return 0
    if re.fullmatch(r"\d+", word):
        return max(1, len(word))
    groups = re.findall(r"[aeiouy]+", word)
    count = len(groups)
    if word.endswith("e") and count > 1 and not word.endswith(("le", "ee")):
        count -= 1
    return max(1, count)


def flesch_reading_ease(text: str) -> float:
    """Flesch Reading Ease (higher = easier). Rough for spoken scripts; use for comparison."""
    sents = sentences(text) or [text]
    tokens = words(text)
    if not tokens:
        return 0.0
    syl = sum(syllables(t) for t in tokens)
    return 206.835 - 1.015 * (len(tokens) / max(1, len(sents))) - 84.6 * (syl / len(tokens))


def stem(word: str) -> str:
    """Crude English stemmer, enough to match 'bridges'/'bridge' and 'windy'/'wind'."""
    w = word.lower().strip("'’")
    for suffix in ("ingly", "edly", "ing", "ies", "ied", "ness", "ers", "est", "ed", "es", "er", "ly", "y", "s"):
        if w.endswith(suffix) and len(w) - len(suffix) >= 3:
            w = w[: -len(suffix)]
            break
    if len(w) > 3 and w[-1] == w[-2] and w[-1] not in "aeiou":
        w = w[:-1]
    return w


def keywords(text: str, stop: Sequence[str] = ()) -> List[str]:
    stopwords = set(STOPWORDS) | {s.lower() for s in stop}
    return [w.lower() for w in words(text) if len(w) > 2 and w.lower() not in stopwords]


def stems(text: str) -> set:
    return {stem(w) for w in keywords(text)}


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, (a or "").lower(), (b or "").lower()).ratio()


def near_duplicates(items: Sequence[str], threshold: float = 0.8) -> List[Tuple[int, int, float]]:
    pairs = []
    for i, a in enumerate(items):
        for j in range(i + 1, len(items)):
            ratio = similarity(a, items[j])
            if ratio >= threshold and word_count(a) >= 4:
                pairs.append((i, j, ratio))
    return pairs


def hook_signals(text: str, topic: str = "") -> dict:
    """Score the opening line's surface features (0-10). A heuristic, not a verdict."""
    first = (sentences(text) or [text or ""])[0]
    tokens = [t.lower() for t in words(first)]
    signals = {
        "specific_number": bool(numbers(first)),
        "second_person": any(t in ("you", "your", "you're", "you’re", "yours") for t in tokens),
        "question": first.strip().endswith("?"),
        "contrast_or_surprise": any(t in CONTRAST_WORDS for t in tokens),
        "topic_named": bool(topic) and bool(stems(topic) & stems(first)),
        "short_enough": 0 < len(tokens) <= 15,
        "greeting_or_meta": is_greeting(first),
        "hedged": bool(hedges(first)),
        "too_long": len(tokens) > 22,
        "early_cta": bool(cta_phrases(first)),
    }
    value = 4.0
    value += 1.5 * signals["specific_number"]
    value += 1.0 * signals["second_person"]
    value += 1.0 * signals["question"]
    value += 1.5 * signals["contrast_or_surprise"]
    value += 1.0 * signals["topic_named"]
    value += 1.0 * signals["short_enough"]
    value -= 3.0 * signals["greeting_or_meta"]
    value -= 1.0 * signals["hedged"]
    value -= 1.5 * signals["too_long"]
    value -= 2.0 * signals["early_cta"]
    return {"line": first, "signals": signals, "score": round(max(1.0, min(10.0, value)), 1)}


STOPWORDS = (
    "the", "and", "for", "are", "but", "not", "you", "your", "with", "this", "that", "from",
    "they", "have", "has", "was", "were", "will", "what", "when", "where", "which", "who",
    "how", "why", "can", "all", "any", "about", "into", "than", "then", "them", "their",
    "there", "here", "its", "it's", "our", "out", "just", "very", "really", "one", "get",
    "got", "like", "make", "made", "does", "did", "doing", "being", "been", "would", "could",
    "should", "every", "some", "more", "most", "much", "many", "also", "only", "even",
)
