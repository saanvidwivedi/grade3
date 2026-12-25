#!/usr/bin/env python3
"""Rebuild the read-aloud clips inside an assessment HTML file.

Each story, poem and question gets a short MP3 (Indian English female voice,
Microsoft en-IN-NeerjaNeural, via the edge-tts package). The MP3s are shrunk with
ffmpeg and written into the file as base64, so the assessment stays one file.

Run this after ANY change to the text of a question, option, story or poem:
    python3 build_clips.py ../../english/english--chp10-chp12--rev1.html

Needs: python3, node, ffmpeg, and `pip install edge-tts` (internet needed to make the voice).
"""
import asyncio, base64, json, os, subprocess, sys, tempfile
import edge_tts

VOICE = "en-IN-NeerjaNeural"
RATE = "-10%"
HERE = os.path.dirname(os.path.abspath(__file__))
START = "/* Read-aloud clips:"

def main(path):
    raw = subprocess.run(["node", os.path.join(HERE, "extract_clips.js"), path],
                         capture_output=True, text=True, check=True).stdout
    texts = json.loads(raw)
    cache = os.path.join(tempfile.gettempdir(), "grade3-read-aloud")
    os.makedirs(cache, exist_ok=True)

    async def make(key, text):
        mp3 = os.path.join(cache, key.replace(":", "_") + ".mp3")
        if not os.path.exists(mp3):
            await edge_tts.Communicate(text, VOICE, rate=RATE).save(mp3)
        small = mp3[:-4] + "-small.mp3"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "22050",
                        "-b:a", "24k", small], check=True)
        return key, "data:audio/mpeg;base64," + base64.b64encode(open(small, "rb").read()).decode()

    async def run():
        sem = asyncio.Semaphore(6)
        async def guarded(k, t):
            async with sem:
                return await make(k, t)
        return dict(await asyncio.gather(*(guarded(k, t) for k, t in texts.items())))

    clips = asyncio.run(run())
    block = ("/* Read-aloud clips: recorded with an Indian English female voice (en-IN-NeerjaNeural). "
             "Each clip is part of this file. Rebuild with tools/read-aloud/build_clips.py. */\n"
             "const CLIPS = " + json.dumps(clips) + ";\n")
    html = open(path, encoding="utf-8").read()
    start = html.index(START)
    end = html.index("\n</script>", start) + 1
    html = html[:start] + block + html[end:]
    open(path, "w", encoding="utf-8").write(html)
    print(f"{len(clips)} clips written to {path}")

if __name__ == "__main__":
    main(sys.argv[1])
