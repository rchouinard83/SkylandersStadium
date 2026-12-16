# Skylanders Stadium

A Pokémon-style turn-based battle game starring Skylanders figures, rendered in **true 3D** with three.js — a floating-island arena, real figure artwork, billboarded toy-figures on pedestals, elemental hit bursts, camera shake and KO animations. No build step, no server needed.

## How to play

Open `Skylanders-Stadium-3D.html` in Chrome or Edge (double-click it, or drag it into a browser window). The older flat version is still available as `Skylanders-Stadium.html`.

- **Campaign** — 8 stages climbing from Rock Pile Patrol to The Ultimate Kaos. Beat a stage to unlock the next (progress is saved in the browser).
- **Training** — free sparring against a Chill practice dummy; nothing is lost.
- **Roster** — all 212 figures across all 6 games (plus Giants, Swap Force, Trap Team, SuperChargers, Senseis, Minis and Trap villains). Search by name/element/game, filter by game, and tap any figure to add it to your team of 3.
- **How to Play** — rules plus the full 10-element advantage chart.

## Battles

- Your team has 3 slots; each figure has its own HP, two basic attacks, a special (costs energy ⚡) and a chargeable **Ultimate** (when the bar is full).
- **Elements** — 10 elements (Fire, Water, Air, Earth, Tech, Life, Undead, Magic, Light, Dark) in a rock-paper-scissors style chart: ×2 damage when strong against, ×½ when resisted.
- **Swap** mid-battle to bring in a fitter figure (the enemy gets one free hit).
- Enemy AI uses specials when it has energy and unleashes ultimates when charged — so does the enemy Kaos at full strength.

## Portal of Power (real figures)

Requires **Chrome or Edge** (WebHID) and an Activision Skylanders Portal of Power (USB VID `0x146B`).

1. Open the game in Chrome/Edge.
2. Go to the **Portal** screen and click **🔌 Connect portal**.
3. Pick “Portal of Power” in the browser's device picker.
4. Place a figure on the pad — it's decoded and joins your team.
5. **Live swap:** if you place a figure you already scanned, it swaps into that team slot.
6. **Swap Force** tops/bottoms are flagged; **Trap Team** traps decode the trapped villain (Chef Pepper Jack, Kaos, etc.) as a bonus fighter.

The tag decoder reads the standard tag layout: serial (u32 LE @0x00), charID (24-bit LE @0x10), error byte (@0x13, nonzero tags rejected), variant (@0x1C, distinguishes SSA / Giants / Swap Force / Trap Team / SuperChargers / Imaginators), and trap villain byte (@0x20).

## No portal? No problem

- Tap any of the 212 figures on the **Roster** screen to build a team.
- Or use the **Portal** screen's *Simulated Scan* box: pick any figure (including trap villains) and hit **📡 Simulate scan** — it generates a real tag byte layout and runs it through the same decoder, logging serial/charID/variant just like real hardware.

## 3D arena

- `Skylanders-Stadium-3D.html` loads `../lib/three.min.js` (three.js r128) and `assets/art_data.js` (base64-embedded figure art so it works from `file://` with no CORS headaches).
- Figures stand on element-colored pedestals with floating HP/Ult bars; attacks lunge, burst in the element's color, float damage numbers and shake the camera; KO'd figures topple over.
- `gen_art.py` regenerates the figure art (ComfyUI + Z-Image Turbo on the local GPU box); `assets/figures/` holds the PNGs and `assets/art_data.js` is the resized base64 bundle used by the game.

## Notes

- Campaign progress persists via localStorage key `skystadium_stage`.
- Figure artwork is AI-generated toy-style renditions (no ripped assets).