# Knowledge-Base Conventions

Every file in `content-intelligence/` follows these rules. They exist so that a
finding can be trusted, traced, updated and contradicted without guesswork.

## 1. Evidence levels (use exactly these tags)

| Tag | Name | Meaning | Typical source |
|-----|------|---------|----------------|
| **[V]** | Verified fact | Stated by the platform itself (help centre, newsroom, official blog, official creator academy, terms) or a directly checkable spec. | support.tiktok.com, newsroom.tiktok.com, support.google.com/youtube, blog.youtube, about.instagram.com, creators.instagram.com, transparency.meta.com, help.snapchat.com |
| **[S]** | Strong evidence | Peer-reviewed research that is replicated, a meta-analysis, or large-scale data with disclosed method. | Journals, meta-analyses |
| **[M]** | Moderate evidence | A single peer-reviewed study, or industry research / documented experiment with a disclosed method and sample. | One study, platform-commissioned research, A/B tests with published data |
| **[O]** | Professional opinion | Consistent advice from practitioners, creators, editors, strategists. Not independently tested. | Interviews, creator talks, editing books, agency guides |
| **[H]** | Hypothesis | Our own inference or an untested claim. Must be tested before it is relied on. | This knowledge base; feeds `experiments/` |

Extra flags that can be added after the tag:

- **(contested)** — credible sources disagree; both sides are recorded.
- **(dated YYYY-MM)** — true when stated, platform may have changed since.
- **(unverified stat)** — a widely repeated number whose original source could not be located. Never use it as a fact.
- **(superseded)** — replaced by newer evidence; keep the entry, link to the replacement.

**Confidence** (High / Medium / Low) is separate from the evidence level. It records how
sure we are that the finding applies to short-form video *today*. A strong lab finding
about attention can still have Medium confidence for TikTok because the context differs.

## 2. Finding format

Use this block for every important discovery in `research/` files:

```markdown
### <ID>: <Short name>
- **What:** one or two sentences.
- **How it works:** the mechanism.
- **Why it works:** the psychological, technical or platform reason.
- **When to use:** situations where it helps.
- **When NOT to use:** situations where it backfires or does not apply.
- **Example:** a concrete short-form example (original, not copied from a creator).
- **Evidence:** [V]/[S]/[M]/[O]/[H] (+ flags) · **Confidence:** High/Medium/Low
- **Sources:** [Title](URL), publisher, date published, accessed YYYY-MM-DD.
```

IDs are a file prefix plus a number: `PSY-01`, `ATT-01`, `RET-01`, `HOOK-R-01`,
`STO-01`, `EDT-01`, `TT-01`, `YTS-01`, `IGR-01`, `FBR-01`, `SNP-01`, `PLT-01`, `ANL-01`,
`NIC-01`, `TRD-01`, `CPY-01`, `AUD-01`; databases use `STF-` (story frameworks), `F-` (formats), `CAT-` (category playbooks), `P` (shared policy notes). Never reuse an ID; mark old entries superseded.

## 3. Source rules (non-negotiable)

1. **Never invent** a statistic, quote, study, URL, algorithm rule or date.
2. Cite only URLs that were actually returned by a search or fetched. If a page could not
   be opened, say "via search summary" after the citation.
3. A number repeated by marketing blogs is not a source. Trace it to the original
   (platform, paper, survey). If that fails, tag it **(unverified stat)** or leave it out.
4. Say what a source *is*: an official doc, a paper, a creator's opinion, a vendor's blog
   that sells analytics. Vendor data is at best [M].
5. Platform facts change. Record the date the platform stated them. Prefer the newest
   official statement, and keep superseded rules with a flag.
6. A video with many views does not prove *why* it succeeded. Keep **observable
   patterns** apart from **causal explanations**.
7. Popular claims that turned out false (e.g. the "goldfish attention span") are recorded
   as debunked, with the evidence, because people will keep asking about them.

## 4. Writing rules

- Practical first: every section ends in something a creator can do.
- Plain language. No filler, no hype, no "game-changer".
- Examples are original. Do not paste creators' scripts.
- Ethics: curiosity and suspense are fine; deception is not. A hook must be paid off by
  the video. No fabricated claims, fake urgency, fake results or bait-and-switch.
- Link related files with relative links, e.g. `[hooks](../research/hooks.md)`.
- Each file starts with a header block:

```markdown
# <Title>
> Part of the Content Intelligence knowledge base · Last updated: YYYY-MM-DD
> Scope: … · Related: …
```

- Each `research/` file ends with **Sources** (full list) and **Open questions / gaps**.

## 5. Updating knowledge

- New evidence that contradicts an entry: update the entry, add **(superseded)** or
  **(contested)**, keep the old claim visible, and log the change in
  `reports/research-progress.md`.
- Do not duplicate: if a finding belongs in another file, link to it.
- Record knowledge gaps in `reports/knowledge-gaps.md`.
- Record testable hypotheses in `experiments/experiments.md`.

## 6. Controlled vocabularies (used by the data files and tools)

**Content categories:** entertainment, comedy, gaming, education, storytelling,
facts-trivia, history, technology, science, sports, business, product-demo, reviews,
documentary, challenges, experiments, tutorials, motivation, news, commentary, fiction.

**Hook modalities:** visual, spoken, text, audio, movement.

**Mechanisms:** information-gap, novelty, expectation-violation, pattern-interrupt,
self-relevance, social-proof, loss-aversion, identity, emotional-arousal, humor,
anticipation, conflict, authority, visual-salience, motion-salience, audio-salience,
concreteness, specificity, contrast, stakes, narrative-transportation, utility.

**Platforms:** tiktok, youtube-shorts, instagram-reels, facebook-reels, snapchat-spotlight.
