"""Generate TikTok-optimized scripts (vertical, 30-60s, hook-first)."""

from __future__ import annotations

import json
import urllib.request
from dataclasses import dataclass
from typing import Any


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3-30b"


@dataclass
class TikTokScript:
    hook: str         # first 1.5s — must intrigue
    body: str         # 15-30s — payoff + 1 specific
    cta: str          # 1-2s — comment/save/follow ask
    on_screen_text: list[str]  # 3-5 short overlays
    target_duration_sec: int


SYSTEM = """You write TikTok scripts for faceless content. Constraints:
- Hook in <= 12 words, must contain a number, contradiction, or question
- Body has ONE specific (a number, a name, a date) — no vague claims
- CTA pulls users to comment OR save (NOT follow — that's algo-suppressed)
- On-screen text: 3-5 lines, all-caps, max 5 words each
- Total spoken duration: 30-60s
- Output JSON only, no markdown
"""


def generate_script(niche: str, topic: str, target_sec: int = 45) -> TikTokScript | None:
    user = (
        f"Niche: {niche}\n"
        f"Topic: {topic}\n"
        f"Target duration: {target_sec}s spoken\n\n"
        "Output JSON: { \"hook\": ..., \"body\": ..., \"cta\": ..., \"on_screen_text\": [...] }"
    )
    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps({
            "model": MODEL,
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
            "stream": False,
            "format": "json",
            "options": {"temperature": 0.7, "num_ctx": 4096},
        }).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            d = json.load(r)
        content = d.get("message", {}).get("content", "")
        parsed = json.loads(content)
        return TikTokScript(
            hook=parsed.get("hook", ""),
            body=parsed.get("body", ""),
            cta=parsed.get("cta", ""),
            on_screen_text=parsed.get("on_screen_text", []),
            target_duration_sec=target_sec,
        )
    except Exception as e:  # noqa: BLE001
        print(f"[script_gen] {type(e).__name__}: {e}")
        return None
