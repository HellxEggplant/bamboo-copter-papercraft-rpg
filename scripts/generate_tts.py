#!/usr/bin/env python3
"""
Batch-generate high-quality neural MP3 voiceovers for all ZH & EN dialogues
in index.html using Microsoft Edge-TTS (no API key required).

Usage:
  python3 scripts/generate_tts.py
"""
import asyncio
import json
import os
import re
import subprocess
import sys
from pathlib import Path
import edge_tts

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
AUDIO_DIR = ROOT / "assets" / "audio"

VOICES = {
    "zh": "zh-CN-XiaoxiaoNeural",
    "en": "en-US-AriaNeural",
}


def extract_scripts_from_html():
    """Parse CREATIVE_SCRIPT and CREATIVE_SCRIPT_EN directly from index.html."""
    node_code = r"""
const fs = require('fs');
const html = fs.readFileSync(process.argv[1], 'utf8');
const mZh = html.match(/const CREATIVE_SCRIPT = (\{[\s\S]*?\n\});/);
const mEn = html.match(/const CREATIVE_SCRIPT_EN = (\{[\s\S]*?\n\});/);
if (!mZh || !mEn) { console.error('Could not locate scripts'); process.exit(1); }
const zh = new Function('return ' + mZh[1])();
const en = new Function('return ' + mEn[1])();
console.log(JSON.stringify({ zh, en }));
"""
    res = subprocess.run(
        ["node", "-e", node_code, str(INDEX_HTML)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)


def clean_for_speech(text: str) -> str:
    text = re.sub(r"[【】\[\]→✋①②③④]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def build_jobs(scripts):
    jobs = []
    for lang in ("zh", "en"):
        sc = scripts[lang]
        # 1. Stage 1 RPG dialogues
        for key, item in sc["rpgDialogues"].items():
            jobs.append((lang, f"rpg_{key}", clean_for_speech(item["text"])))
        # 2. Stage 2 Lab reactions (kids & pro)
        for key, item in sc["labReactions"].items():
            jobs.append((lang, f"lab_{key}_kids", clean_for_speech(item["kids"])))
            jobs.append((lang, f"lab_{key}_pro", clean_for_speech(item["pro"])))
        # 3. Stage 4 Appliances (kids & pro)
        for key, item in sc["appliances"].items():
            jobs.append((lang, f"app_{key}_kids", clean_for_speech(item["kids"])))
            jobs.append((lang, f"app_{key}_pro", clean_for_speech(item["pro"])))
    return jobs


async def synth_one(sem, lang, clip_id, text):
    out_dir = AUDIO_DIR / lang
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{clip_id}.mp3"
    voice = VOICES[lang]
    async with sem:
        for attempt in range(3):
            try:
                communicate = edge_tts.Communicate(text, voice, rate="+2%")
                await communicate.save(str(out_path))
                return clip_id, out_path.stat().st_size
            except Exception as e:
                if attempt == 2:
                    raise RuntimeError(f"Failed {lang}/{clip_id}: {e}") from e
                await asyncio.sleep(1.0)


async def main():
    scripts = extract_scripts_from_html()
    jobs = build_jobs(scripts)
    print(f"Synthesizing {len(jobs)} neural MP3 clips via Edge-TTS...")
    sem = asyncio.Semaphore(5)
    results = await asyncio.gather(*(synth_one(sem, *job) for job in jobs))
    total_kb = sum(sz for _, sz in results) / 1024
    print(f"Done! Generated {len(results)} MP3 files ({total_kb:.1f} KB total) in {AUDIO_DIR}")


if __name__ == "__main__":
    asyncio.run(main())
