"""Command-line interface: ``python -m shortform_intel <command> --help``."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from . import analytics, analyze, develop, hooklib, kb, platforms, retention, scoring, script
from .vocab import CATEGORIES, HOOK_FAMILIES, LENGTH_BANDS, MECHANISMS, MODALITIES, PLATFORMS


def _print(data, as_json: bool, text: str) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False) if as_json else text)


def cmd_score(args: argparse.Namespace) -> int:
    model = scoring.load_model()
    estimates = None
    if args.script:
        report = retention.analyze(script.load(Path(args.script)))
        estimates = report.estimates
    results = [
        scoring.score(scoring.load_scorecard(Path(p)), model, objective=args.objective, estimates=estimates)
        for p in args.cards
    ]
    if len(results) > 1 or args.compare:
        comparison = scoring.compare(results, model)
        if args.json:
            print(json.dumps({"results": [r.to_dict() for r in results], "comparison": comparison}, indent=2))
        else:
            for r in results:
                print(scoring.render_text(r), end="\n\n")
            print(scoring.render_compare(comparison))
        return 0
    _print(results[0].to_dict(), args.json, scoring.render_text(results[0]))
    return 0


def cmd_retention(args: argparse.Namespace) -> int:
    parsed = script.load(Path(args.file), wps=args.wps)
    limit = None
    if args.platform:
        spec = platforms.load_platforms()[args.platform]["specs"].get("max_length_s", {})
        limit = spec.get("planning_value")
    report = retention.analyze(parsed, platform_max=limit)
    _print(report.to_dict(), args.json, retention.render_text(report, show_beats=not args.no_beats))
    return 1 if args.strict and report.stats.get("high_flags") else 0


def cmd_hooks(args: argparse.Namespace) -> int:
    library = hooklib.load_hooks()
    if args.hooks_cmd == "validate":
        report = hooklib.validate_hooks(library, min_count=kb.HOOK_MIN)
        for w in report.warnings:
            print(f"warning: {w}")
        for e in report.errors:
            print(f"error: {e}")
        print(f"{len(library)} hooks: {len(report.errors)} errors, {len(report.warnings)} warnings")
        return 0 if report.ok else 1
    if args.hooks_cmd == "show":
        hook = next((h for h in library if h["id"].lower() == args.id.lower()), None)
        if not hook:
            print(f"no hook with id {args.id}", file=sys.stderr)
            return 1
        print(json.dumps(hook, indent=2, ensure_ascii=False))
        return 0
    if args.hooks_cmd == "draft":
        brief = develop.Brief(idea=args.topic, category=args.category, audience=args.audience)
        brief.validate()
        defaults = json.loads((develop.DATA_DIR / "categories.json").read_text())["categories"][args.category]
        angles = develop.select_angles(brief)
        drafts = develop.draft_hooks(brief, defaults, angles, n=args.n, max_risk=args.max_risk)
        if args.json:
            print(json.dumps(drafts, indent=2, ensure_ascii=False))
        else:
            for i, d in enumerate(drafts, 1):
                print(f"{i:>2}. [{d['family']}/{d['id']}] {d['draft']}")
                print(f"     model: {d['model_example']}")
                print(f"     frame 1: {d['first_frame']}")
        return 0
    results = hooklib.search_hooks(
        library, text=args.text or "", family=args.family, category=args.category, modality=args.modality,
        mechanism=args.mechanism, length=args.length, max_risk=args.max_risk,
    )[: args.limit]
    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for h in results:
            print(f"{h['id']:<8} {h['name']:<36} {h['structure']}")
        print(f"{len(results)} shown")
    return 0


def cmd_platform(args: argparse.Namespace) -> int:
    package = json.loads(Path(args.package).read_text(encoding="utf-8"))
    plan = platforms.adaptation_plan(package, args.platforms or PLATFORMS)
    _print(plan, args.json, platforms.render_plan(plan))
    return 1 if args.strict and any(e["fails"] for e in plan.values()) else 0


def cmd_analytics(args: argparse.Namespace) -> int:
    report = analytics.diagnose(analytics.load_rows(Path(args.file)))
    _print(report, args.json, analytics.render_text(report))
    return 0


def cmd_analyze(args: argparse.Namespace) -> int:
    result = analyze.analyze_video(Path(args.file), category=args.category, topic=args.topic or "")
    _print(result, args.json, analyze.render_text(result))
    return 0


def cmd_develop(args: argparse.Namespace) -> int:
    brief = develop.Brief(
        idea=args.idea, category=args.category, audience=args.audience,
        platforms=args.platforms or ["tiktok", "youtube-shorts", "instagram-reels"],
        length_s=args.length, objective=args.objective,
    )
    package = develop.develop(brief, llm=args.llm, model=args.model)
    markdown = develop.render_markdown(package)
    if args.prompt_pack:
        print(develop.prompt_pack(brief, package))
        return 0
    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "package.md").write_text(markdown, encoding="utf-8")
        (out / "package.json").write_text(json.dumps(package, indent=2, ensure_ascii=False), encoding="utf-8")
        (out / "script.txt").write_text(package["script"], encoding="utf-8")
        (out / "prompt-pack.md").write_text(develop.prompt_pack(brief, package), encoding="utf-8")
        card = {"title": brief.idea, "objective": brief.objective,
                "scores": {c["id"]: {"score": None, "why": c["question"]} for c in scoring.load_model()["criteria"]}}
        (out / "scorecard.template.json").write_text(json.dumps(card, indent=2), encoding="utf-8")
        print(f"Wrote {out}/package.md, package.json, script.txt, prompt-pack.md, scorecard.template.json")
        return 0
    _print(package, args.json, markdown)
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    text = Path(args.script).read_text(encoding="utf-8")
    payload = develop.export_moneyprinter(text, subject=args.subject, voice=args.voice, ai_model=args.ai_model or "")
    data = json.dumps(payload, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(data + "\n", encoding="utf-8")
        print(f"Wrote {args.out}. Queue it with:\n  curl -X POST http://localhost:8080/api/generate "
              f"-H 'Content-Type: application/json' -d @{args.out}")
    else:
        print(data)
    return 0


def cmd_kb(args: argparse.Namespace) -> int:
    if args.kb_cmd == "build-hooks":
        print(f"Wrote {kb.build_hooks()}")
        return 0
    if args.kb_cmd == "stats":
        rows = kb.stats()
        _print(rows, args.json, kb.render_stats(rows))
        return 0
    result = kb.check()
    for w in result["warnings"]:
        print(f"warning: {w}")
    for e in result["errors"]:
        print(f"error: {e}")
    print(f"kb check: {len(result['errors'])} errors, {len(result['warnings'])} warnings")
    return 0 if not result["errors"] else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m shortform_intel", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("score", help="score one or more scorecards (JSON or 'criterion: score # why' text)")
    p.add_argument("cards", nargs="+")
    p.add_argument("--objective", choices=["balanced", "reach", "education", "community", "conversion", "entertainment"])
    p.add_argument("--script", help="script/transcript to estimate criteria the card leaves out")
    p.add_argument("--compare", action="store_true")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_score)

    p = sub.add_parser("retention", help="second-by-second retention analysis of a script or transcript")
    p.add_argument("file")
    p.add_argument("--platform", choices=PLATFORMS)
    p.add_argument("--wps", type=float, default=script.DEFAULT_WPS, help="words per second for untimed scripts")
    p.add_argument("--no-beats", action="store_true")
    p.add_argument("--strict", action="store_true", help="exit 1 if any high-severity flag")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_retention)

    p = sub.add_parser("hooks", help="search, show, draft or validate hooks")
    hs = p.add_subparsers(dest="hooks_cmd", required=True)
    s = hs.add_parser("search")
    s.add_argument("--text")
    s.add_argument("--family", choices=list(HOOK_FAMILIES))
    s.add_argument("--category", choices=CATEGORIES)
    s.add_argument("--modality", choices=MODALITIES)
    s.add_argument("--mechanism", choices=MECHANISMS)
    s.add_argument("--length", choices=LENGTH_BANDS)
    s.add_argument("--max-risk", choices=hooklib.ETHICS_LEVELS, default="high")
    s.add_argument("--limit", type=int, default=25)
    s.add_argument("--json", action="store_true")
    s = hs.add_parser("show")
    s.add_argument("id")
    s = hs.add_parser("draft")
    s.add_argument("--topic", required=True)
    s.add_argument("--category", choices=CATEGORIES, default="education")
    s.add_argument("--audience", default="curious general viewers")
    s.add_argument("--n", type=int, default=12)
    s.add_argument("--max-risk", choices=hooklib.ETHICS_LEVELS, default="medium")
    s.add_argument("--json", action="store_true")
    hs.add_parser("validate")
    p.set_defaults(func=cmd_hooks)

    p = sub.add_parser("platform", help="check a video package against platform specs and plan adaptations")
    p.add_argument("package")
    p.add_argument("--platforms", nargs="+", choices=PLATFORMS)
    p.add_argument("--strict", action="store_true", help="exit 1 if any check fails")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_platform)

    p = sub.add_parser("analytics", help="diagnose performance data (CSV/JSON) against the account's own baseline")
    p.add_argument("file")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_analytics)

    p = sub.add_parser("analyze", help="analyse an existing video from its transcript")
    p.add_argument("file")
    p.add_argument("--category", choices=CATEGORIES)
    p.add_argument("--topic")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_analyze)

    p = sub.add_parser("develop", help="turn an idea into a full production package")
    p.add_argument("--idea", required=True)
    p.add_argument("--category", choices=CATEGORIES, default="education")
    p.add_argument("--audience", default="curious general viewers")
    p.add_argument("--platforms", nargs="+", choices=PLATFORMS)
    p.add_argument("--length", type=int, help="target length in seconds (default: category default)")
    p.add_argument("--objective", choices=["balanced", "reach", "education", "community", "conversion", "entertainment"])
    p.add_argument("--llm", choices=["ollama"], help="write the script with a local Ollama model")
    p.add_argument("--model", help="Ollama model (default: OLLAMA_MODEL or llama3.1:8b)")
    p.add_argument("--out", help="directory to write package.md, package.json, script.txt, prompt-pack.md")
    p.add_argument("--prompt-pack", action="store_true", help="print a prompt for any LLM instead of the package")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_develop)

    p = sub.add_parser("export-moneyprinter", help="turn a finished script into a MoneyPrinter /api/generate payload")
    p.add_argument("script")
    p.add_argument("--subject", required=True)
    p.add_argument("--voice", default="en_us_001")
    p.add_argument("--ai-model")
    p.add_argument("--out")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("kb", help="knowledge-base maintenance")
    ks = p.add_subparsers(dest="kb_cmd", required=True)
    ks.add_parser("check")
    st = ks.add_parser("stats")
    st.add_argument("--json", action="store_true")
    ks.add_parser("build-hooks")
    p.set_defaults(func=cmd_kb)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (ValueError, FileNotFoundError, RuntimeError) as err:
        print(f"error: {err}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
