# Content Intelligence (optional)

`content-intelligence/` is a self-contained knowledge base and toolkit for planning better
short-form videos before MoneyPrinter renders them. It does not change the backend, the API or
the worker, and it needs no extra dependencies (Python standard library only).

Full guide: [content-intelligence/README.md](../content-intelligence/README.md) ·
principles and file map: [MASTER_KNOWLEDGE.md](../content-intelligence/MASTER_KNOWLEDGE.md).

## What it gives you

- A researched, evidence-graded knowledge base on hooks, retention, storytelling, editing,
  platform rules, analytics and copywriting.
- A pipeline that turns an idea into a production package (audience, angles, hooks, a timed script
  skeleton, scene breakdown, platform versions, titles/captions, a 15-criterion score).
- Analysers for scripts and transcripts (second-by-second retention flags), platform fit, and
  performance data.

## Using it with MoneyPrinter

```bash
cd content-intelligence

# 1. Develop the idea (offline workbook, or --llm ollama to draft with your Ollama model)
python -m shortform_intel develop --idea "Why some bridges hum in the wind" \
    --category science --length 30 --out packages/bridges

# 2. Write/fix the script, then check it
python -m shortform_intel retention packages/bridges/script.txt --platform youtube-shorts

# 3. Export a MoneyPrinter job that narrates the script verbatim
python -m shortform_intel export-moneyprinter packages/bridges/script.txt \
    --subject "Why some bridges hum in the wind" --out packages/bridges/job.json

# 4. Queue it (backend and worker running)
curl -X POST http://localhost:8080/api/generate \
    -H "Content-Type: application/json" -d @packages/bridges/job.json
```

`--llm ollama` uses the same `OLLAMA_BASE_URL` and `OLLAMA_MODEL` variables as the backend.

### Limits of the bridge

- Only the voiceover carries over. MoneyPrinter still chooses its own stock footage, subtitles and
  music; the package's visual, on-screen text and edit notes do not.
- The export works through `customPrompt`: the job asks the selected Ollama model to return the
  script word for word. Small models occasionally paraphrase; check the generated script in the
  job log.
- MoneyPrinter splits the script on ". " for text-to-speech, so keep sentences short.
- Write packages under `content-intelligence/packages/` (git-ignored), not `temp/`: the worker empties `temp/` before every job.

### Platform policy note

The default MoneyPrinter output (AI voice over stock footage from one template) is the content type
most exposed to YouTube's inauthentic-content policy and Meta's unoriginal-content rules. See
[platform adaptation](../content-intelligence/frameworks/platform-adaptation.md). Add genuine
original value per video: your own research, angle, narration or footage.

### Pipeline inputs to check before monetising

- **Pexels:** free commercial use, but not for footage with brands or logos in relation to goods and services, and no bulk collection for AI training.
- **TikTok TTS:** MoneyPrinter calls an undocumented TikTok endpoint with your `TIKTOK_SESSION_ID` login cookie. Keep that cookie secret (it gives access to the account), expect the endpoint to break without notice, and consider a licensed TTS voice for monetised channels.
- **Songs/:** you need the rights to any music you upload.

Details and sources: [content formats F-41](../content-intelligence/databases/content-formats.md).

## Tests

```bash
uv run pytest content-intelligence/tests
```
