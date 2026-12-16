#!/usr/bin/env python3
"""Generate Skylanders Stadium art via local ComfyUI (Z-Image Turbo).

Usage: python3 gen_art.py [name1 name2 ...]   (generates those figures, or a default batch)
Outputs PNGs into assets/figures/ keyed by slugified name.
Transparent background: generate on flat chroma-green, then key it out with PIL.
"""
import io, json, os, re, sys, time, urllib.request, uuid

COMFY = "http://localhost:8188"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "assets", "figures")
os.makedirs(OUT, exist_ok=True)

STYLE = ("full body toy figurine of {name}, {desc}, stylized 3D video game character render, "
         "Skylanders toy-to-life style, vibrant saturated colors, glossy plastic toy look, "
         "dynamic action stance, standing on nothing, isolated on solid bright green chroma background hex 00FF00, "
         "game character select art, high detail, centered, whole body visible head to toe")

FIGURES = {
    # SSA starters & villains
    "Spyro": "small purple dragon with green horns and wings, spiky back",
    "Stealth Elf": "agile green elf with hood, face mask, bow and quiver",
    "Trigger Happy": "small gold coin-gun-toting gold prospector gnome with hat and pistols",
    "Gill Grunt": "tall blue fish warrior with trident and head fins",
    "Zap": "yellow electric robot with lightning bolt antenna",
    "Bash": "large grey rock golem with crystal spikes",
    "Dino-Rang": "boomerang-throwing dinosaur ranger in green primitive armor",
    "Prism Break": "crystal golem with glowing prismatic gems",
    "Eruptor": "lava volcano golem with molten orange cracks and fire plume head",
    "Voodood": "orc warrior with axe and bone armor",
    "Wrath": "medieval dark knight in black armor with flaming sword",
    "Sunburn": "phoenix-like fire sorceress with flame wings",
    "Ghost Roaster": "red chili pepper demon with ghost-flame powers",
    "Hex": "mad wizard with glowing green magic staff and purple robes",
    "Chop Chop": "cyclops brute with giant club",
    "Cynder": "black female dragon with wings and venom tail",
    "Double Trouble": "two-headed two-tone troll with twin hammers",
    "Drobot": "robot with buzzsaw arms",
    "Drill Sergeant": "army boot sergeant with drill leg",
    "Boomer": "purple rocket-pack imp with bombs",
    "Wham-Shell": "blue shell warrior with twin anchors",
    "Slam Bam": "blue ice yeti with big fists",
    "Ignitor": "caveman fire thrower with wild hair",
    "Flameslinger": "red fire warrior with flame whip",
    "Lava Barf Eruptor": "bulging magma golem spewing lava",
    "Warnado": "green sky ranger with glider cape and boomerang",
    "Sonic Boom": "blue crystal sonar bat-ears sky ranger with headphones",
    "Lightning Rod": "purple tech sky ranger with lightning rod staff",
    "Wind-up": "clockwork wind-up sky ranger with key on back",
    "Hoot Loop": "owl sky ranger with clockwork wings",
    "Trap Shadow": "ninja shadow sky ranger with katana",
    "Dune Bug": "scarab sky ranger with shield",
    "Star Strike": "paladin sky ranger with glowing hammer",
    "Pop Fizz": "mad scientist with bubbling flasks",
    "Sprung": "jack-in-the-box spring sky ranger",
    "Riptide": "pirate sky ranger with water hook",
    "Bump Up": "sumo sky ranger with red gloves",
    "Shroomboom": "green mushroom archer",
    "Tree Rex": "colossal tree golem with leafy crown",
    "Wrecking Ball": "grey armored wrecking-ball rhino",
    "Camo": "chameleon stealth ranger",
    "Zook": "white-furred yeti warrior with ice axe",
    "Thumpback": "green dinosaur with armored back",
    "Hot Head": "lava golem with fiery mohawk",
    "Hot Dog": "fire hot dog warrior with mustard blaster",
    "Chill": "blue ice wraith with frozen chains",
    "Bad Juju": "voodoo mask doctor with green spirit magic",
    "Golden Queen": "golden female villain with crown and magic",
    "Nightfall": "purple night witch with dark magic",
    "Astroblast": "alien overlord with cosmic energy",
    "Kaos": "tall wizard villain with red skin, black robes, hooked staff, wild white hair",
    "Chompy Mage": "wizard in chompy-puppet costume with green magic",
    "Chef Pepper Jack": "chef villain with pepper-pod hat and chili magic",
    "Dr. Krankcase": "green mad scientist with goo and top hat",
    "Hood Sickle": "hooded reaper villain with glowing sickle",
    "Wolfgang": "wolf warrior with dual axes",
    "Tread Head": "rolling brawler skylander",
    "Flashwing": "golden pegasus with light wings",
    "Swarm": "insect queen with swarm of bees",
    "Crusher": "rock titan golem",
    "Jet-Vac": "green vacuum-suit skylander with jetpack",
    "Fright Rider": "skeleton rider on skeletal horse",
    "Eye-Brawl": "cyclops with giant fist gauntlet",
    "Shroomboom2": "x",
    "Bouncer": "purple trampoline-belly bouncer skylander",
    "Sprocket": "rocket-gear skylander",
    "Ninjini": "ninja genie with twin blades",
    # SuperChargers
    "Score Hound": "racing hound driver with helmet and blade",
    "Food Fight": "hungry warrior with burger shield",
    "Char": "blue fire elemental with torch arms",
    "Wallop": "grey boxing golem with spring arms",
    "Ouch": "spiky red punk brawler",
    "Trail Blazer": "red racing skylander with flame cycle helmet",
    "Bash2": "x",
    "Fisticuffs": "boxer gorilla with golden gloves",
    "Overshoot": "green archer skylander with boom bow",
    "Overshape": "x",
    "Hobart": "x",
    "Ollie": "x",
    "Ghostbuster": "x",
    # Trap Team heroes
    "Overshadow": "x",
    "Wolfgang2": "x",
    "Overshell": "x",
}

def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')

def gen(name, desc, w=768, h=1024, seed=None):
    out_path = os.path.join(OUT, slug(name) + ".png")
    if os.path.exists(out_path) and os.path.getsize(out_path) > 10000:
        return out_path, "cached"
    prompt = STYLE.format(name=name, desc=desc)
    wf = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_bf16.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b.safetensors", "type": "lumina2", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        "4": {"class_type": "ModelSamplingAuraFlow", "inputs": {"shift": 3.0, "model": ["1", 0]}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "6": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["5", 0]}},
        "7": {"class_type": "EmptySD3LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
        "8": {"class_type": "KSampler", "inputs": {"seed": seed or int.from_bytes(os.urandom(4),'big') % 2**31, "steps": 10, "cfg": 1.0,
             "sampler_name": "res_multistep", "scheduler": "simple", "denoise": 1.0,
             "model": ["4", 0], "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["7", 0]}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {"filename_prefix": "sstadium", "images": ["9", 0]}},
    }
    def post(url, data):
        req = urllib.request.Request(url, data=json.dumps(data).encode(), headers={"Content-Type": "application/json"})
        return json.load(urllib.request.urlopen(req, timeout=600))
    pid = str(uuid.uuid4())
    r = post(f"{COMFY}/prompt", {"prompt": wf, "client_id": pid})
    prompt_id = r["prompt_id"]
    while True:
        h = json.load(urllib.request.urlopen(f"{COMFY}/history/{prompt_id}", timeout=30))
        if prompt_id in h:
            entry = h[prompt_id]
            if entry.get("status", {}).get("status_str") == "error":
                raise RuntimeError(f"comfy error for {name}: {entry}")
            break
        time.sleep(1.5)
    imgs = h[prompt_id]["outputs"]
    fname = None
    for node in imgs.values():
        for im in node.get("images", []):
            fname = im["filename"]; sub = im.get("subfolder", "")
            src = f"{COMFY}/view?filename={fname}&subfolder={sub}&type=output"
            break
        if fname: break
    raw = urllib.request.urlopen(src, timeout=60).read()
    # key out chroma green -> transparent, crop
    from PIL import Image
    img = Image.open(io.BytesIO(raw)).convert("RGBA")
    px = img.load()
    wpx, hpx = img.size
    for y in range(hpx):
        for x in range(wpx):
            r_, g_, b_, a = px[x, y]
            if g_ > 150 and g_ - r_ > 60 and g_ - b_ > 60:
                px[x, y] = (r_, g_, b_, 0)
            elif g_ > 110 and g_ - r_ > 40 and g_ - b_ > 40:
                px[x, y] = (r_, g_, b_, int(255 * (1 - (g_ - max(r_, b_)) / 145)))
    bbox = img.getbbox()
    if bbox: img = img.crop(bbox)
    img.save(out_path)
    return out_path, "ok"

if __name__ == "__main__":
    names = sys.argv[1:]
    if not names:
        names = [n for n in FIGURES if FIGURES[n] != "x"][:6]
    for n in names:
        desc = FIGURES.get(n, "mystical fantasy warrior hero")
        if desc == "x": desc = "mystical fantasy warrior hero"
        try:
            p, st = gen(n, desc)
            print(f"{st:8s} {n} -> {p}", flush=True)
        except Exception as e:
            print(f"FAIL     {n}: {e}", flush=True)