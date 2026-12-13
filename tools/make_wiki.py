"""Write the GitHub wiki pages (one per zombie, an Enemies index with a gallery) into ./wiki.
Usage: python tools/make_wiki.py [WIKI_DIR]"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "wiki")
os.makedirs(OUT, exist_ok=True)
Z = json.load(open(os.path.join(ROOT, "tools", "zombies.json"), encoding="utf-8"))
IMG = "https://raw.githubusercontent.com/m4bwav/pixel-horde/main/docs/images/"
REPO = "https://github.com/m4bwav/pixel-horde"
REQ = REPO + "/issues/new?template=zombie-request.md"
PAGE = lambda z: z["name"].replace(" ", "-")

TONE = {
    "goofy": ("Goofy", "Slow and clumsy. Breaks into a little dance when it reaches a patrol point, and now and then trips over its own feet while chasing you, falls flat and gets back up."),
    "cool": ("Cool", "Fast and sure of itself. From about 220 units away it crouches and pounces at you in a low leap, striking as it lands (5 second cooldown)."),
    "scary": ("Scary", "Heavy hitter. The first time it sees you it roars twice, then sprints at 1.8 times its speed for 4 seconds."),
    "special": ("Special", ""),
    "boss": ("Boss", ""),
}
SPECIAL = {
    "s0": "Keeps 160 to 380 units away and lobs a glowing green glob of acid every 2.5 seconds (range 750). The glob splashes and leaves a 64-unit acid puddle that burns for 3 seconds. Other zombies are spared.",
    "s1": "Walks up to you, swells over four frames and bursts: a blast of 45 damage within 220 units that hurts zombies too. It also bursts when killed, so shoot it from a distance.",
    "s2": "Twice the size of a walker, with 900 health. Roars and shakes the ground when it first sees you, then slams: 35 crush damage within 150 units, a cloud of dust, a screen shake and a knock-back.",
}
SHARED = """## Shared by every zombie
- Rises from the ground when spawned, then idles, wanders and chases.
- Three attacks picked at random: an overhead claw, a lunging bite and a double swipe.
- Three deaths: falls on its back, face down, or slumps to its knees. The body stays a while, then fades.
- Bleeds where you hit it and leaves splats on walls and floors.
- Headshots do extra damage, and a killing headshot pops the head off.
- Its own groans, alerts, pain and death sounds, pitched to its tone."""

def nav(i):
    prev, nxt = Z[i - 1], Z[(i + 1) % len(Z)]
    return f"[< {prev['name']}]({PAGE(prev)}) · [Enemies](Enemies) · [{nxt['name']} >]({PAGE(nxt)})"

for i, z in enumerate(Z):
    tone_name, tone_text = TONE[z["tone"]]
    behaviour = SPECIAL.get(z["id"], tone_text)
    lines = [
        f"# {z['name']}", "", nav(i), "",
        f"<img src=\"{IMG}zombies/{z['slug']}.png\" alt=\"{z['name']}\" width=\"300\">", "",
        f"**Look:** {z['look']}.", "",
        "| | |", "|---|---|",
        f"| Kind | {z['kind']} |",
        f"| Tone | {tone_name} |",
        f"| Health | {z['health']} |",
        f"| Speed | {z['speed']} |",
        f"| Melee damage | {z['damage']} |",
        f"| Spawn class | `{z['cls']}` |", "",
        "## Behaviour", "", behaviour, "",
        SHARED, "",
        f"Spawn it from the spawn menu: **NPCs > Pixel Horde > {z['name']}**, or in the console: `ent_create {z['cls']}`.", "",
        f"Want a zombie like this one but different? [Request a zombie]({REQ}).",
    ]
    open(os.path.join(OUT, PAGE(z) + ".md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

# Enemies index with a gallery
g = ["# Enemies", "",
     f"All {len(Z)} Pixel Horde zombies. Every one is original, non-franchise pixel art: no characters from any game, film or show. Click a zombie for its page.", "",
     "| Zombie | Kind | Tone | Health | Speed | Damage |", "|---|---|---|---|---|---|"]
for z in Z:
    g.append(f"| [{z['name']}]({PAGE(z)}) | {z['kind']} | {TONE[z['tone']][0]} | {z['health']} | {z['speed']} | {z['damage']} |")
g += ["", "## Gallery", ""]
row = []
for k, z in enumerate(Z):
    row.append(f"<a href=\"{PAGE(z)}\"><img src=\"{IMG}zombies/{z['slug']}.png\" alt=\"{z['name']}\" title=\"{z['name']}\" width=\"150\"></a>")
    if len(row) == 6 or k == len(Z) - 1:
        g.append(" ".join(row)); g.append(""); row = []
g += ["## Tones", "",
      "The 30 walkers come in three tones that share stats and a special move:", ""]
for t in ("goofy", "cool", "scary"):
    g.append(f"- **{TONE[t][0]}**: {TONE[t][1]}")
g += ["", f"Missing a zombie you want? [Request one]({REQ})."]
open(os.path.join(OUT, "Enemies.md"), "w", encoding="utf-8").write("\n".join(g) + "\n")

home = f"""# Pixel Horde

![Pixel Horde]({REPO}/raw/main/.github/images/banner.png)

Pixel Horde adds {len(Z)} original pixel-art zombies to Garry's Mod: 30 walkers in three tones, two special infected and a boss. They are flat sprites that always face you, drawn and animated for this mod. None of them comes from a game, film or show: these are non-franchise zombies.

- [Installing](Installing)
- [Enemies](Enemies): every zombie, with stats, behaviour and a gallery
- [Requesting a zombie](Requesting-a-zombie)
- [Building from source](Building-from-source)
- [Credits](Credits)
"""
open(os.path.join(OUT, "Home.md"), "w", encoding="utf-8").write(home)

open(os.path.join(OUT, "Installing.md"), "w", encoding="utf-8").write(f"""# Installing

1. Subscribe to **DrGBase** on the Steam Workshop (item 1560118657). Pixel Horde is built on its nextbot base and does nothing without it.
2. Subscribe to Pixel Horde on the Workshop, or copy the `pixelhorde` folder from [the repository]({REPO}) into `garrysmod/addons/`.
3. Start a map, open the spawn menu, go to **NPCs > Pixel Horde** and spawn a few.

Server owners: every zombie is a normal entity class, so `ent_create npc_pixelhorde_z00` and NPC spawner tools work. The class list is on [Enemies](Enemies).

If nothing shows in the spawn menu, check the console for `[pixelhorde]`: it says whether DrGBase was found.
""")

open(os.path.join(OUT, "Requesting-a-zombie.md"), "w", encoding="utf-8").write(f"""# Requesting a zombie

New zombies are welcome. [Open a zombie request]({REQ}) and say:

- who it was before it turned (a job, a hobby, an outfit),
- the tone: goofy, cool or scary,
- anything it should do: a special move, a sound, a way it dies.

Keep it original. Requests for characters from a game, film, show or other franchise are closed, because the point of Pixel Horde is zombies anyone can use.
""")

open(os.path.join(OUT, "Building-from-source.md"), "w", encoding="utf-8").write(f"""# Building from source

The addon in the repository is ready to drop into `garrysmod/addons/`. It was generated from frame folders by the `gmod-sprite-npc` command of [modwright](https://github.com/m4bwav/modwright), an agent plugin for modding PC games. modwright writes the shared nextbot base, one entity file per zombie, the spawn menu entries and `addon.json` from a JSON spec.

`tools/make_images.py` builds the banner, logo and gallery images from the cut-out stills, and `tools/make_wiki.py` writes these wiki pages from `tools/zombies.json`.
""")

open(os.path.join(OUT, "Credits.md"), "w", encoding="utf-8").write("""# Credits

- Zombie art: generated on a local PC with Z-Image Turbo (Apache 2.0), then cut out, cleaned up and animated frame by frame with our own scripts.
- Sounds: groans, alerts, pain, deaths and roars generated with Stable Audio (Stability AI Community License; Powered by Stability AI), hits and misses synthesised.
- Nextbot base: DrGBase (Workshop 1560118657), required, not included.
- Built with [modwright](https://github.com/m4bwav/modwright).
""")

open(os.path.join(OUT, "_Sidebar.md"), "w", encoding="utf-8").write(
    "**[Home](Home)**\n\n- [Installing](Installing)\n- [Enemies](Enemies)\n" +
    "".join(f"  - [{z['name']}]({PAGE(z)})\n" for z in Z) +
    "- [Requesting a zombie](Requesting-a-zombie)\n- [Building from source](Building-from-source)\n- [Credits](Credits)\n")
open(os.path.join(OUT, "_Footer.md"), "w", encoding="utf-8").write(
    f"[Pixel Horde]({REPO}) · original, non-franchise zombies · [request a zombie]({REQ})\n")
print("pages", len(os.listdir(OUT)))
