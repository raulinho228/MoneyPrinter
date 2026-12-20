"""Controlled vocabularies shared by the data files and tools (see CONVENTIONS.md §6)."""

from typing import Dict, Tuple

CATEGORIES: Tuple[str, ...] = (
    "entertainment",
    "comedy",
    "gaming",
    "education",
    "storytelling",
    "facts-trivia",
    "history",
    "technology",
    "science",
    "sports",
    "business",
    "product-demo",
    "reviews",
    "documentary",
    "challenges",
    "experiments",
    "tutorials",
    "motivation",
    "news",
    "commentary",
    "fiction",
)

MODALITIES: Tuple[str, ...] = ("visual", "spoken", "text", "audio", "movement")

MECHANISMS: Tuple[str, ...] = (
    "information-gap",
    "novelty",
    "expectation-violation",
    "pattern-interrupt",
    "self-relevance",
    "social-proof",
    "loss-aversion",
    "identity",
    "emotional-arousal",
    "humor",
    "anticipation",
    "conflict",
    "authority",
    "visual-salience",
    "motion-salience",
    "audio-salience",
    "concreteness",
    "specificity",
    "contrast",
    "stakes",
    "narrative-transportation",
    "utility",
)

PLATFORMS: Tuple[str, ...] = (
    "tiktok",
    "youtube-shorts",
    "instagram-reels",
    "facebook-reels",
    "snapchat-spotlight",
)

#: Hook family key -> (ID prefix, description)
HOOK_FAMILIES: Dict[str, Tuple[str, str]] = {
    "curiosity": ("CUR", "Information gaps, incomplete information, unexplained specifics"),
    "mystery": ("MYS", "Suspense, delayed reveals, unexplained events, investigations"),
    "contrarian": ("CON", "Myth-busting, truthful but surprising claims, correcting beliefs"),
    "question": ("QUE", "Questions to the viewer: quiz, self-assessment, hypothetical"),
    "results": ("RES", "Results-first, proof, before/after, transformation"),
    "demonstration": ("DEM", "Showing a process, trick, product or satisfying action"),
    "story": ("STY", "Narrative openings: in medias res, personal stories, characters"),
    "educational": ("EDU", "Value promises, lists, how-to, frameworks, mistakes"),
    "emotional": ("EMO", "Relatability, identity, POV, nostalgia, empathy, awe"),
    "humor": ("HUM", "Comedy openings: absurd premise, misdirection, exaggeration"),
    "challenge": ("CHL", "Stakes, challenges, experiments, tests, constraints"),
    "audio": ("AUD", "Sound-led hooks: SFX, music drop, voice, ASMR, silence"),
    "visual": ("VIS", "First-frame composition, on-screen text, scale, motion, faces"),
    "social": ("SOC", "Community, participation, replies, series, callbacks"),
    "authority": ("AUT", "Credibility, insider access, expertise, news, receipts"),
}

LENGTH_BANDS: Tuple[str, ...] = ("under-15s", "15-30s", "30-60s", "60-90s", "90-180s")

EVIDENCE_LEVELS: Dict[str, str] = {
    "V": "Verified fact (official platform statement or checkable spec)",
    "S": "Strong evidence (replicated peer-reviewed research / meta-analysis)",
    "M": "Moderate evidence (single study or documented industry data)",
    "O": "Professional opinion (practitioner consensus, untested)",
    "H": "Hypothesis (our inference, to be tested)",
}
