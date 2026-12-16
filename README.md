# Source Verification & Fact-Check

> Verifies every claim, quote and number; separates fact from analysis; flags contradictions.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Strategy and research). Version 1.2.0.

Fact-checks every load-bearing claim, quote and number before it reaches a video script or screen. Uses lateral reading, traces claims back to primary sources, verifies quotes word for word in their original context, sanity-checks numbers (units, scale, base rates, dates), applies news rules (two independent sources, confirmed vs reported vs analysis labels, as-of timestamps), flags contradictions and writes a verification report with a verdict per claim. Use when someone says "fact-check this", "verify my script", "is this true", "check these numbers", "did they really say that", "sources disagree", "is this source reliable", or before publishing any news, science, history or health video.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/source-verification.git ~/.claude/skills/source-verification
```

Project-only install: clone into `<your-project>/.claude/skills/source-verification` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `source-verification` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the source-verification skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  news-script-check.md
references/
  news-rules.md
scripts/
  ledger_check.py
templates/
  verification-report.md
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
