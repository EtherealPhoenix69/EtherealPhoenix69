"""Generate public-facing daily transmissions; never read private repositories."""
from datetime import datetime, timezone
from pathlib import Path
import html
import json
import math
import os
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
NOW = datetime.now(timezone.utc)
DAY = NOW.date().toordinal()
USER = "EtherealPhoenix69"
FACTS = [
    ("Light takes time to travel, so distant astronomical objects are observed in their past.", "https://science.nasa.gov/universe/"),
    ("A nonlinear system need not be chaotic; chaos is one possible form of behavior.", "https://www.scholarpedia.org/article/Chaos"),
    ("A gravitational wave is a propagating disturbance in spacetime.", "https://science.nasa.gov/universe/gravitational-waves/"),
    ("The Moon's phases reflect changing viewing geometry, not Earth's shadow.", "https://science.nasa.gov/moon/moon-phases/"),
]
THOUGHTS = ["Certainty is a hypothesis, not a destination.", "A model is a question we ask reality.", "The observer is also a system.", "The map is useful precisely because it is not the territory."]
ABSURDITIES = ["Optimized the problem. Forgot the objective.", "Reality failed its unit tests. Again.", "The experiment was reproducible. Unfortunately.", "The documentation was found in a parallel universe."]
LORE = ["The observer received a signal from its own future.", "The architect discovered a staircase that descended into itself.", "The glitch requested a peer review.", "The wanderer found a map with no origin."]
PALETTES = [("#67e8f9", "#a78bfa"), ("#a78bfa", "#fb7185"), ("#e5ad76", "#67e8f9"), ("#60a5fa", "#e879f9")]

def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "EtherealPhoenix69-profile/1.0", "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=15) as result:
        return json.load(result)

def clean(value):
    return str(value).replace("\n", " ").replace("|", "&#124;").replace("<", "&lt;").replace(">", "&gt;")[:450]

def public_projects():
    rows = []
    for name in ("Project-BIM-Management-System", "Engineering-Calculator"):
        try:
            item = get_json(f"https://api.github.com/repos/{USER}/{name}")
            if item.get("private") is not False:
                continue
            rows.append(f"| [{name}](https://github.com/{USER}/{name}) | {item['stargazers_count']} | {item['forks_count']} | {clean(item.get('pushed_at', 'Unknown'))} |")
        except Exception:
            rows.append(f"| {name} | Unavailable | Unavailable | Unavailable |")
    return rows

def history():
    try:
        data = get_json(f"https://en.wikipedia.org/api/rest_v1/feed/onthisday/events/{NOW:%m/%d}")
        events = data.get("events", [])
        if events:
            event = events[DAY % len(events)]
            return f"{event['year']}: {clean(event['text'])} ([source](https://en.wikipedia.org/wiki/{NOW:%B}_{NOW.day}))"
    except Exception:
        pass
    return "Historical feed unavailable. No event asserted."

def cosmic():
    try:
        data = get_json(f"https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY&date={NOW:%Y-%m-%d}")
        return f"{clean(data['title'])} — [NASA Astronomy Picture of the Day](https://apod.nasa.gov/apod/astropix.html). Image rights remain with their respective holders."
    except Exception:
        return "[NASA Astronomy Picture of the Day](https://apod.nasa.gov/apod/astropix.html) — live metadata unavailable."

def generate():
    fact, source = FACTS[DAY % len(FACTS)]
    phrase = THOUGHTS[DAY % len(THOUGHTS)]
    joke = ABSURDITIES[(DAY // 2) % len(ABSURDITIES)]
    lore = LORE[(DAY // 3) % len(LORE)]
    a, b = PALETTES[DAY % len(PALETTES)]
    word = ["OBSERVE", "PARADOX", "ENTROPY", "UNKNOWN"][DAY % 4]
    encoded = word.encode().hex(" ")
    points = " ".join(f"{480+150*math.sin(3*t+(DAY%7)*.23):.1f},{100+72*math.sin(2*t):.1f}" for t in (i*2*math.pi/720 for i in range(721)))
    art = f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="240" viewBox="0 0 960 240"><title>Daily mathematical Lissajous curve</title><rect width="960" height="240" rx="12" fill="#080b13"/><polyline points="{points}" fill="none" stroke="{a}" stroke-width="1.5"/><circle cx="480" cy="100" r="85" fill="none" stroke="{b}" stroke-dasharray="2 7" opacity=".4"/><text x="480" y="215" text-anchor="middle" fill="{b}" font-family="monospace" font-size="12">{NOW:%Y-%m-%d} // DAILY MATHEMATICAL SIGNAL</text></svg>\n'
    (ROOT / "assets" / "daily-anomaly.svg").write_text(art, encoding="utf-8")
    rows = "\n".join(public_projects())
    doc = f"""# Daily transmission // {NOW:%Y-%m-%d} UTC

![Generated mathematical artwork](../assets/daily-anomaly.svg)

**Science (curated, rotating fact):** {fact} [Source]({source})

**Philosophy (original):** {phrase}

**Absurdity (fiction):** {joke}

**Anomaly report and lore (fiction):** {lore}

**Cosmic imagery:** {cosmic()}

**On this day:** {history()}

**Hidden signal:** Decode the ASCII hexadecimal `{encoded}`.

## Public repository telemetry

| Repository | Stars | Forks | Last push (UTC) |
| --- | ---: | ---: | --- |
{rows}

[Return to the anomaly](../README.md)
"""
    (ROOT / "archive" / "daily-transmission.md").write_text(doc, encoding="utf-8")

if __name__ == "__main__":
    generate()
