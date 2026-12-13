# Pixel Horde

![Pixel Horde: original pixel-art zombies for Garry's Mod](.github/images/banner.png)

Pixel Horde adds 33 pixel-art zombies to Garry's Mod: 30 walkers, two special infected and a boss. They are flat sprites that always face you, drawn and animated for this mod.

**Every zombie is original, non-franchise art.** None of them comes from a game, film or show, so you can use them in videos, servers and maps without borrowing anyone's characters.

<p align="center">
<img src="docs/images/zombies/clown-zombie.png" width="180" alt="Clown Zombie">
<img src="docs/images/zombies/bride-zombie.png" width="180" alt="Bride Zombie">
<img src="docs/images/zombies/brute.png" width="180" alt="Brute">
<img src="docs/images/zombies/astronaut-zombie.png" width="180" alt="Astronaut Zombie">
<img src="docs/images/zombies/bloater.png" width="180" alt="Bloater">
</p>

![In game on gm_construct](docs/images/screenshots/horde.jpg)

## What they do
- **Goofy** walkers dance at patrol points and trip over their own feet while chasing you.
- **Cool** walkers crouch and pounce at you.
- **Scary** walkers roar, then sprint.
- The **Spitter** keeps its distance and lobs glowing acid that burns the floor.
- The **Bloater** swells up and bursts next to you, or when you kill it.
- The **Brute** is a 900-health boss that roars and slams the ground.

Every zombie has three attacks and three deaths picked at random, bleeds where you hit it, loses its head to a killing headshot, and has its own sounds. Stats and a page for each zombie are in the [Enemies wiki](https://github.com/m4bwav/pixel-horde/wiki/Enemies).

## Install
1. Subscribe to **DrGBase** on the Steam Workshop ([item 1560118657](https://steamcommunity.com/sharedfiles/filedetails/?id=1560118657)). Pixel Horde needs it.
2. Subscribe to Pixel Horde on the Workshop, or copy the [pixelhorde](pixelhorde) folder into `garrysmod/addons/`.
3. Open the spawn menu: **NPCs > Pixel Horde**.

## Request a zombie
Want a zombie that isn't here yet? [Open a zombie request](https://github.com/m4bwav/pixel-horde/issues/new?template=zombie-request.md) with who it was before it turned and whether it should be goofy, cool or scary. Requests must be original: no characters from other franchises.

## How it was made
The addon was generated with [modwright](https://github.com/m4bwav/modwright), an agent plugin for modding PC games, whose `gmod-sprite-npc` command turns frame folders and a JSON spec into a DrGBase sprite-nextbot addon. The art was generated locally with Z-Image Turbo, then cut out and animated frame by frame; the sounds were made with Stable Audio (Powered by Stability AI) and a synthesiser. Full credits: [wiki](https://github.com/m4bwav/pixel-horde/wiki/Credits).

## License
[MIT](LICENSE).
