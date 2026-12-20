"""Parse scripts and transcripts into timed beats.

Script format (see templates/video-script.md)::

    TITLE: Why bridges hum
    PLATFORM: tiktok
    ---
    ## HOOK
    [0:00] VISUAL: cable vibrating, close-up | TEXT: This bridge sings | VO: This bridge sings at night. {open:why}
    [0:03] CUT | VO: Engineers spent four years trying to stop it.
    (pause 0.5)
    [0:09] VO: The answer was a row of tiny fins. {payoff:why}

* Header lines ``KEY: value`` come before an optional ``---`` line.
* A body line is one beat. It may start with a timestamp: ``[0:03]``, ``[0:03-0:06]``,
  ``0:03``, ``(0:03)``, ``[3s]`` or ``[00:00:03]``.
* Segments are separated by ``|`` and tagged ``VO:``, ``TEXT:``, ``VISUAL:``, ``SFX:``,
  ``MUSIC:``, ``CUT``. An untagged segment is voiceover.
* ``## NAME`` lines set the section label for the beats that follow.
* Loop markers: ``{open}``, ``{open:id}``, ``{close:id}``, ``{payoff}``, ``{payoff:id}``.
* ``(pause 0.5)`` or ``[PAUSE 1s]`` inserts a silent beat.

Transcripts: SRT, WebVTT, whisper JSON (``segments`` with ``start``/``end``/``text``),
or plain text (one sentence per beat, timing estimated).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import textutil

DEFAULT_WPS = 2.6  # words per second of voiceover (~156 wpm); see data/retention_rules.json
VISUAL_ONLY_SECONDS = 1.5
READING_CPS = 15.0  # characters per second for on-screen text

TAG_ALIASES = {
    "vo": "vo", "v.o.": "vo", "v.o": "vo", "voiceover": "vo", "voice": "vo", "narrator": "vo",
    "say": "vo", "spoken": "vo", "dialogue": "vo", "speaker": "vo", "line": "vo",
    "text": "text", "ost": "text", "on-screen": "text", "onscreen": "text", "caption": "text",
    "title": "text", "super": "text", "overlay": "text",
    "visual": "visual", "shot": "visual", "b-roll": "visual", "broll": "visual", "scene": "visual",
    "camera": "visual", "image": "visual", "footage": "visual", "graphic": "visual",
    "sfx": "sfx", "sound": "sfx", "fx": "sfx",
    "music": "music", "track": "music",
    "note": "note", "edit": "note", "direction": "note",
}

TIME_RE = re.compile(
    r"^\s*[\[(]?\s*(?P<start>(?:\d{1,2}:)?\d{1,2}:\d{2}(?:[.,]\d+)?|\d+(?:\.\d+)?s)"
    r"(?:\s*[-–]\s*(?P<end>(?:\d{1,2}:)?\d{1,2}:\d{2}(?:[.,]\d+)?|\d+(?:\.\d+)?s))?\s*[\])]?\s*"
)
PAUSE_RE = re.compile(r"^\s*[\[(]\s*pause\s*(?P<sec>\d+(?:\.\d+)?)\s*s?\s*[\])]\s*$", re.I)
MARKER_RE = re.compile(r"\{\s*(open|close|payoff)\s*(?::\s*([\w-]+))?\s*\}", re.I)
HEADER_RE = re.compile(r"^([A-Z][A-Z _-]{1,30}):\s*(.+)$")


@dataclass
class Beat:
    index: int
    start: Optional[float] = None
    end: Optional[float] = None
    vo: str = ""
    text: str = ""
    visual: str = ""
    sfx: str = ""
    music: str = ""
    cut: bool = False
    pause: bool = False
    section: str = ""
    opens: List[str] = field(default_factory=list)
    closes: List[str] = field(default_factory=list)
    payoffs: List[str] = field(default_factory=list)
    notes: str = ""

    @property
    def duration(self) -> float:
        if self.start is None or self.end is None:
            return 0.0
        return max(0.0, self.end - self.start)

    @property
    def words(self) -> int:
        return textutil.word_count(self.vo)

    @property
    def visual_change(self) -> bool:
        return bool(self.cut or self.visual or self.text)

    def to_dict(self) -> dict:
        return {
            "index": self.index,
            "start": round(self.start or 0.0, 2),
            "end": round(self.end or 0.0, 2),
            "section": self.section,
            "vo": self.vo,
            "text": self.text,
            "visual": self.visual,
            "sfx": self.sfx,
            "music": self.music,
            "cut": self.cut,
            "pause": self.pause,
            "opens": self.opens,
            "closes": self.closes,
            "payoffs": self.payoffs,
        }


@dataclass
class Script:
    meta: Dict[str, str]
    beats: List[Beat]
    timed: bool  # True when timing came from the source rather than estimates

    @property
    def duration(self) -> float:
        return max((b.end or 0.0) for b in self.beats) if self.beats else 0.0

    @property
    def full_vo(self) -> str:
        return " ".join(b.vo for b in self.beats if b.vo)

    @property
    def title(self) -> str:
        return self.meta.get("title", "")


def parse_time(value: str) -> float:
    value = value.strip().replace(",", ".")
    if value.endswith("s"):
        return float(value[:-1])
    parts = [float(p) for p in value.split(":")]
    seconds = 0.0
    for part in parts:
        seconds = seconds * 60 + part
    return seconds


def _apply_markers(beat: Beat, text: str) -> str:
    for kind, ident in MARKER_RE.findall(text):
        ident = ident or "main"
        kind = kind.lower()
        if kind == "open":
            beat.opens.append(ident)
        elif kind == "close":
            beat.closes.append(ident)
        else:
            beat.payoffs.append(ident)
            beat.closes.append(ident)
    return MARKER_RE.sub("", text).strip()


def _parse_segment(beat: Beat, segment: str) -> None:
    segment = _apply_markers(beat, segment.strip())
    if not segment:
        return
    if re.fullmatch(r"(cut|hard cut|transition|jump cut|smash cut)\.?", segment, re.I):
        beat.cut = True
        return
    match = re.match(r"^([A-Za-z][A-Za-z .-]{0,12}):\s*(.*)$", segment)
    tag = None
    body = segment
    if match and match.group(1).strip().lower() in TAG_ALIASES:
        tag = TAG_ALIASES[match.group(1).strip().lower()]
        body = match.group(2).strip().strip('"“”')
    if tag is None:
        tag = "vo"
        body = segment.strip('"“”')
    if tag == "note":
        beat.notes = (beat.notes + " " + body).strip()
        return
    if tag == "visual" and re.search(r"\bcut\b", body, re.I):
        beat.cut = True
    current = getattr(beat, tag)
    setattr(beat, tag, (current + " " + body).strip() if current else body)


def parse_script(text: str) -> Script:
    lines = text.splitlines()
    meta: Dict[str, str] = {}
    body_start = 0
    if "---" in [line.strip() for line in lines]:
        divider = [line.strip() for line in lines].index("---")
        for line in lines[:divider]:
            match = HEADER_RE.match(line.strip())
            if match:
                meta[match.group(1).strip().lower().replace(" ", "_")] = match.group(2).strip()
        body_start = divider + 1
    else:
        # Leading header lines without a divider.
        for i, line in enumerate(lines):
            match = HEADER_RE.match(line.strip())
            key = match.group(1).strip().lower() if match else ""
            if match and key in ("title", "platform", "length", "objective", "audience", "topic", "category"):
                meta[key] = match.group(2).strip()
                body_start = i + 1
            elif line.strip():
                break

    beats: List[Beat] = []
    section = ""
    any_time = False
    for raw in lines[body_start:]:
        line = raw.strip()
        if not line or line.startswith("<!--") or line.startswith("//"):
            continue
        if line.startswith("#"):
            section = line.lstrip("#").strip().lower()
            continue
        pause = PAUSE_RE.match(line)
        if pause:
            beat = Beat(index=len(beats), pause=True, section=section)
            beat.end = float(pause.group("sec"))  # temporarily store duration
            beats.append(beat)
            continue
        beat = Beat(index=len(beats), section=section)
        time_match = TIME_RE.match(line)
        if time_match and (":" in time_match.group("start") or time_match.group(0).strip().startswith(("[", "("))):
            beat.start = parse_time(time_match.group("start"))
            if time_match.group("end"):
                beat.end = parse_time(time_match.group("end"))
            line = line[time_match.end():]
            any_time = True
        for segment in line.split("|"):
            _parse_segment(beat, segment)
        if beat.vo or beat.text or beat.visual or beat.sfx or beat.music or beat.cut:
            beats.append(beat)
    _assign_timing(beats, timed=any_time)
    return Script(meta=meta, beats=beats, timed=any_time)


def estimate_duration(beat: Beat, wps: float = DEFAULT_WPS) -> float:
    if beat.pause:
        return beat.end or 0.5
    spoken = beat.words / wps if beat.words else 0.0
    reading = len(beat.text) / READING_CPS if beat.text and not beat.vo else 0.0
    floor = VISUAL_ONLY_SECONDS if (beat.visual or beat.cut or beat.sfx) else 0.8
    return max(spoken, reading, floor if not beat.words else 0.6)


def _assign_timing(beats: List[Beat], timed: bool, wps: float = DEFAULT_WPS) -> None:
    """Fill missing start/end values, keeping any given timestamps."""
    cursor = 0.0
    for i, beat in enumerate(beats):
        if beat.pause:
            length = beat.end or 0.5
            beat.start, beat.end = cursor, cursor + length
            cursor = beat.end
            continue
        if beat.start is None:
            beat.start = cursor
        nxt = next((b.start for b in beats[i + 1 :] if b.start is not None and not b.pause), None)
        # Pauses between this beat and the next timed beat take time from this beat.
        pause_after = 0.0
        for later in beats[i + 1 :]:
            if not later.pause:
                break
            pause_after += later.end or 0.5
        if beat.end is None:
            if timed and nxt is not None and nxt - pause_after > beat.start:
                beat.end = nxt - pause_after
            else:
                beat.end = beat.start + estimate_duration(beat, wps)
        cursor = max(cursor, beat.end)


# --------------------------------------------------------------------------- transcripts

SRT_TIME = r"(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3}|\d{1,2}:\d{2}[,.]\d{1,3})"
CUE_RE = re.compile(SRT_TIME + r"\s*-->\s*" + SRT_TIME)


def _cues_to_script(cues: List[Tuple[float, float, str]], meta: Dict[str, str]) -> Script:
    beats = []
    for start, end, text in cues:
        clean = re.sub(r"<[^>]+>", "", text).strip()
        if not clean:
            continue
        beat = Beat(index=len(beats), start=start, end=end)
        beat.vo = _apply_markers(beat, clean)
        beats.append(beat)
    return Script(meta=meta, beats=beats, timed=True)


def parse_srt_or_vtt(text: str) -> Script:
    cues: List[Tuple[float, float, str]] = []
    blocks = re.split(r"\n\s*\n", text.replace("\r\n", "\n"))
    for block in blocks:
        lines = [l for l in block.strip().splitlines() if l.strip()]
        for i, line in enumerate(lines):
            match = CUE_RE.search(line)
            if match:
                start, end = parse_time(match.group(1)), parse_time(match.group(2))
                cues.append((start, end, " ".join(lines[i + 1 :])))
                break
    return _cues_to_script(cues, {})


def parse_whisper_json(text: str) -> Script:
    data = json.loads(text)
    segments = data.get("segments") if isinstance(data, dict) else data
    if not isinstance(segments, list):
        raise ValueError("JSON transcript needs a 'segments' list with start/end/text")
    cues = [(float(s["start"]), float(s["end"]), str(s.get("text", ""))) for s in segments]
    meta = {"language": str(data.get("language", ""))} if isinstance(data, dict) else {}
    return _cues_to_script(cues, meta)


def parse_plain_text(text: str, wps: float = DEFAULT_WPS) -> Script:
    beats = [Beat(index=i, vo=s) for i, s in enumerate(textutil.sentences(text))]
    for beat in beats:
        beat.vo = _apply_markers(beat, beat.vo)
    _assign_timing(beats, timed=False, wps=wps)
    return Script(meta={}, beats=beats, timed=False)


def load(path: Path, wps: float = DEFAULT_WPS) -> Script:
    """Load a script or transcript, choosing the parser from the extension and content."""
    path = Path(path)
    text = path.read_text(encoding="utf-8")
    suffix = path.suffix.lower()
    if suffix == ".json":
        return parse_whisper_json(text)
    if suffix in (".srt", ".vtt") or CUE_RE.search(text[:2000]):
        return parse_srt_or_vtt(text)
    looks_structured = bool(
        re.search(r"(?mi)^\s*(\[|\()?\d{1,2}:\d{2}", text)
        or re.search(r"(?mi)^\s*(vo|text|visual|sfx|music|---)\b", text)
        or re.search(r"(?m)^#{1,3} ", text)
    )
    script = parse_script(text) if looks_structured else parse_plain_text(text, wps)
    if not script.meta.get("title"):
        script.meta.setdefault("title", path.stem.replace("-", " ").replace("_", " "))
    return script
