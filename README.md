# Skylanders Stadium

A turn-based battle game starring your Skylanders figures, rendered in **true 3D** with three.js — a floodlit stadium with a bouncing crowd, big screens, dramatic battle intros and close-up attack cameras. Every fighter is a real 3D model in the arena. No build step, no server needed.

## How to play

Open `Skylanders-Stadium-3D.html` in Chrome or Edge (double-click it, or drag it into a browser window). `index.html` is a copy of the same game; the older flat version is still available as `Skylanders-Stadium.html`. Works from `file://` — no internet required.

- **Campaign** — 8 stages climbing from Rock Pile Patrol to The Ultimate Kaos. Beat a stage to unlock the next (progress is saved in the browser).
- **Training** — free sparring against a Chill practice dummy; nothing is lost.
- **Roster** — all 212 figures across the 6 games (plus Giants, Swap Force, Trap Team, SuperChargers, Senseis, Minis and Trap villains). Search by name/element/game, filter by game, tap any figure to add it to your team of 3.
- **How to Play** — rules plus the full 10-element advantage chart.

## The fighters

- Every figure appears with its **genuine Skylanders figure render** from `assets/figures/*.png` — 206 renders covering all 223 roster entries (variants, Swap Force tops/bottoms, traps and SuperChargers included). The same art is used on roster cards, team slots and in the 3D arena, where it stands as a camera-facing textured billboard on the figure's element pedestal.
- `assets/art_data.js` embeds the whole set as base64 webp so the art still loads from `file://`, where browsers block local fetches.
- Figures with no render fall back to an **original procedural 3D model** from three.js geometry: eight articulated body plans (biped hero, quadruped beast, unicorn dragon, winged flyer, chunky golem, gadget robot, floating spirit, coiled serpent). Each of the 130 unique figures has a **hand-checked character spec** — body plan, colours, horns, wings, tails, spikes, signature weapons and hats/helms taken from the official Skylanders wiki renders.
- Fighters **breathe and sway while idle**, wind up and lunge per move type (melee / projectile / magic), flinch when hit, topple over when KO'd and hop with arms up on victory.
- Glossy clearcoat "toy plastic" finish, element-coloured pedestal discs and floating name/HP/ult bars.

### Your own 3D models (optional)

- Drop a file at `assets/models/<slug>.glb` (slug = figure name lowercased with dashes, e.g. `spyro.glb`) and it loads automatically when that figure joins a battle.
- On `file://` browsers that block local fetches, use **📦 Load my 3D models** on the menu screen: pick `.glb` files and they are stored in your browser (IndexedDB) and used instead of the procedural model.
- Supplied models are auto-scaled to battle height, grounded, and play their own idle clip if they have one.

### Roster thumbnails

Every roster card and team slot shows the figure's **genuine Skylanders render** (the same art used in the arena). If a render is ever missing, the card falls back to a small live 3D render of the procedural arena model, generated in the background when the card first appears, so the grid fills in quickly without blocking play.

## Portal of Power (real figures)

Requires **Chrome or Edge** (WebHID) and an Activision Skylanders Portal of Power (USB VID `0x146B`).

1. Open the game in Chrome/Edge.
2. Go to the **Portal** screen and click **🔌 Connect portal**.
3. Pick "Portal of Power" in the browser's device picker.
4. Place a figure on the pad — it's decoded and joins your team.
5. **Live swap:** placing a figure you already scanned swaps it into that team slot.
6. **Swap Force** tops/bottoms are flagged; **Trap Team** traps decode the trapped villain as a bonus fighter.

## No portal? No problem

- Tap any figure on the **Roster** screen to build a team.
- On the **Portal** screen, use the *Simulated Scan* box: pick any figure (including trap villains) and press **📡 Simulate scan** — it builds a real tag byte layout and runs it through the same decoder as real hardware, logging serial, charID and variant.

The tag decoder reads the standard layout: serial (u32 LE @0x00), charID (24-bit LE @0x10), error byte (@0x13, nonzero tags rejected), variant (@0x1C) and trap villain byte (@0x20).

## Battles

- Your team has 3 slots; each figure has its own HP, two basic attacks, a special (costs energy ⚡) and a chargeable **Ultimate**.
- **Elements** — 10 elements (Fire, Water, Air, Earth, Tech, Life, Undead, Magic, Light, Dark) in a rock-paper-scissors chart: ×2 damage when strong against, ×½ when resisted. Popups announce "⚡ ELEMENT ADVANTAGE ×2!" / "🛡 RESISTED ×½" hits.
- **Swap** mid-battle to bring in a fitter figure (the enemy gets one free hit); if a figure is KO'd, the next survivor jumps into the fight automatically.
- Enemy AI uses specials when it has energy and unleashes ultimates when charged.

## Presentation

- **Stadium** — circular pitch with element trim and a star emblem, stepped stands, 660 instanced crowd members who bounce and cheer, light towers with spotlights, two giant screens showing live HP, sky gradient and drifting clouds.
- **Battle intro** — camera sweeps the stadium, each fighter drops in under a light beam with a name banner, then BATTLE START!
- **Cameras** — wide shot for move selection, close-ups on the attacker, hit-cam on big blows, slow-motion zoom on KOs, victory orbit around the winner.
- **Commentary** — an original play-by-play bar narrates every move, plus floating damage numbers.
- **Audio** — all-original WebAudio sound effects and a looping chiptune-style battle tune, generated in code. Mute with the 🔊 button (saved between sessions) or in the pause menu.
- **Kid-friendly UI** — chunky buttons, smooth-draining HP bars that change colour, energy/ult meters, pause menu (resume / sound / restart / quit), victory and defeat screens with Replay, Next Stage and Menu.
- Touch and mouse both work; layout adapts to phone portrait and landscape.

## Screens

See `screenshots/` — menu, roster, team pick, intro banner, battle start, mid-battle, pause, victory pose, results and phone portrait/landscape.

## Notes

- Everything here (models, stadium, music, sounds, commentary, UI) is original work generated in code; no ripped assets.
- Progress, mute setting and team persist in browser localStorage; supplied 3D models persist in IndexedDB.