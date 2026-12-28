#!/usr/bin/env python3
"""One-shot generator for the PushPop Interactive site."""
import os, html, hashlib

ROOT = "/Users/openclaw/PushpopInteractiveWebsite"
SITE = "https://pushpopgames.com"
YOUTUBE = "https://www.youtube.com/@PushPopInteractive"
EMAIL = "pushpopinteractive@gmail.com"

SOUNDTRACKS = {
    "neonomaly": "1hO_cD8gJ3Y",
    "noceternal": "m87lbzvGpBI",
    "ornithopter": "vMjMCAu4irU",
}

GAMES = [
    dict(
        slug="neonomaly", name="Neonomaly", status="out",
        store="https://apps.apple.com/app/id6794191670",
        media="cover",
        tagline="You are the anomaly.",
        one="Tear through the machine in a warship of pure light — wipe squadrons, stack an obscene arsenal, and blow out the Core.",
        tags=["Shmup", "Arcade", "Cyberpunk Neon"],
        desc=[
            "The simulation found something it can't delete: you. Neonomaly hurls you into the machine itself — every ship, laser, and explosion drawn in searing neon, the grid burning cyan at the surface and bleeding red the deeper you punch through its layers.",
            "Wipe entire squadrons and strip the firepower off their wreckage. Stack it into an arsenal the system was never built to survive. Then dive all the way down to the Core — the machine's beating brain — and overload it until the whole grid goes dark.",
        ],
        shots=[],
    ),
    dict(
        slug="ornithopter", name="Ornithopter", status="out",
        store="https://apps.apple.com/app/id6804266549",
        media="cover",
        tagline="One tap to fly. A whole world to cross.",
        one="A one-touch flight across the world of Returnity — hand-pixelled zones and dungeons, stacking power-ups, and a little brass dragonfly you can trick out.",
        tags=["One-Touch Arcade", "Pixel Art", "Set in Returnity"],
        desc=[
            "Ornithopter is a one-touch flyer set in the world of Returnity. Tap to flap a gold-and-emerald mechanical dragonfly through Greenfield's towers, the Greywake Crypt, the Wetlands, the Great Desert, the lava of the Volcanic Lands and the ice of the Frozen Tundra — every zone drawn in pixel art and followed by its own dungeons, all the way to The Broken Halo.",
            "It is never just pillars. Wraiths chase, orreries spin, lava surges, ceilings crush, gates slam, glowcaps light the dark. Fire a Shield, Steel Form, Triskelion, Greedy Ghost or Rewind Watch from the SKILL button — and stack them. Upgrade the Gold Magnet, unlock new skins, and trade with the Traveling Merchant between zones.",
            "No accounts, no ads, no internet required. Your progress stays on your device.",
        ],
        shots=[],
    ),
    dict(
        slug="brightbarrow", name="Brightbarrow", status="dev",
        media="cover",
        tagline="The dead don't stay down — and neither do you.",
        one="An action RPG of wildly different heroes, a world you walk end to end, and loot worth dying for — beat it and it comes back hungrier.",
        tags=["Action RPG", "Loot Hunt", "Class Builds"],
        desc=[
            "Brightbarrow is an action RPG cut to the old shape: click, carve, and watch the floor fill with drops. Every class splits down paths deep enough that a single run can only ever master one — a split-souled crusader, a magical girl who shifts into werewolf or demonkin, an ensouled golem, a Lorekeeper hiding the fastest blade alive. Specialize hard, or die generic.",
            "A connected world you actually walk: the Blackmoor graveyard, the Mirefen swamp, sunny Goldfields, snow-capped Frostmere, and the dark beneath them — sunken crypts, lava-lit Emberfell, and a minotaur's Labyrinth that grows a new maze every time you enter. Last Lantern is home: healer, gambler, and a stash for the hoard.",
            "Loot in every shade from junk to legend, boss signature uniques, champion packs and roaming rares that hunt you back. Put the bosses down and the world doesn't end — it wakes up as NIGHTMARE, then HELL, rescaled and meaner, with better things to drop.",
        ],
        shots=[],
    ),
    dict(
        slug="noceternal", name="Noceternal", status="soon",
        media="cover",
        tagline="The horde doesn't stop. Neither do you.",
        one="Carry the last red dragon egg through the horde. Then build your towers and fight beside them until it hatches.",
        tags=["Horde Survival", "Tower Defense", "Roguelite"],
        captions={
            "shot-1.jpg": "Flame and Storm Towers fire into a horde as the Ashen Warden holds the walls of the Frostbound Ossuary",
            "shot-2.jpg": "The Grave Wizard unleashes ice and lightning on a swarm of winged demons in the Eclipse Citadel",
            "shot-3.jpg": "The Grave Wizard fights Miremaw Alpha with dragonfire as the horde closes in across the Drowned Fen",
        },
        desc=[
            "The last red dragon egg is on your back. For twelve minutes, weave through the horde as your weapons fire automatically. Collect Soul Shards and level up until a single bolt of lightning can jump through fifteen enemies. Is it worth doubling back for the Salvage behind that boss? It might buy you a tower.",
            "Set the egg in the Ember Cradle and the hunt turns into tower defense. You get three work orders before each assault. Lay spike pits outside the gate, upgrade a ballista or put a Flame Tower where the last wave broke through. There are eight kinds of towers to unlock.",
            "When the horde hits the walls, you’re still out there fighting. Push through the crowd to break a Siegebreaker’s armor so your towers can finish it off. Survive the final siege at the Heart of the Volcano and you’ll name the dragon that hatches. It fights alongside you in New Game+.",
            "Want a single twelve-minute run? Pick one of nine heroes and jump into a Night Hunt in Quick Play.",
        ],
        shots=[],
    ),
    dict(
        slug="domainwar", name="Domain War", status="soon",
        media="cover",
        tagline="Defeat a god. Claim their domain.",
        one="Build a kingdom one card at a time. Defeat the god of fire and the next firestorm is yours to cast.",
        tags=["Kingdom Builder", "Deckbuilder", "Auto-Battler"],
        captions={
            "shot-1.jpg": "Hefen unleashes Firestorm between the two armies in the battle against the Chaos Agent",
            "shot-2.jpg": "Ogoth sends a Tidal Wave crashing through Kryos’s forces on a frozen battlefield",
            "shot-3.jpg": "Vivili traps Harmonia’s soldiers in roots as a pack of beasts charges across the grass",
        },
        desc=[
            "There’s one empty hex left in your kingdom. Do you station a Watchtower beside the altar, send another squad to the front or merge two matching cards and save that space for the next wave?",
            "When the armies clash, your troops fight on their own. You pick the moment to intervene. As Ogoth, sweep attackers away from your altar with a Tidal Wave. As Vivili, pin the enemy in place with roots and set the wolves on them.",
            "Each of the four gods has three rivals. Beat one and you claim their domain, right down to the power they just used against you. By the thirteenth battle, you’ll bring four gods’ powers to the fight against Chaos.",
        ],
        shots=[],
    ),
    dict(
        slug="orbcrash", name="Orbcrash", status="out",
        store="https://apps.apple.com/app/id6782451083",
        media="cover",
        tagline="Merge. Burst. Chain. Repeat.",
        one="A juicy, colorful match-roguelike — squish jelly orbs until the whole board erupts.",
        tags=["Match Roguelike", "Chain Reactions", "Fully Offline"],
        desc=[
            "Orbcrash is a juicy, colorful match-roguelike. Slide squishy jelly orbs together so colors merge and grow, burst them in glorious cascades, and buy game-changing Charms between rounds to beat each round's rising target.",
            "One burst sets off the next. Stack your Charms into wild, run-defining combos, fill the meter, and unleash the screen-clearing ORBFALL — a cascade that sweeps the whole board.",
            "No accounts, no ads, no internet required. Your progress stays on your device.",
        ],
        shots=["shot-title.jpg", "shot-gameplay.jpg", "shot-shop.jpg"],
    ),
    dict(
        slug="squishfall", name="Squishfall", status="dev",
        media="cover",
        tagline="Drop. Absorb. Overload.",
        one="Drop squishy orbs into the tank — same colors absorb, grow unstable, and burst the pile into chain reactions.",
        tags=["Physics Puzzle", "Chain Reactions", "Arcade"],
        desc=[
            "Squishfall is a physics puzzler about beautiful overreactions. Drop squishy colored orbs into the tank and watch same colors absorb each other, swelling into unstable masses that wobble on the edge of catastrophe.",
            "When a mass finally bursts, it clears space, collapses the pile, and sets off juicy chain reactions that ripple through the whole tank. Every drop is a small decision; every burst is a payoff.",
        ],
        shots=[],
    ),
    dict(
        slug="kingdom-blackjack", name="Kingdom Blackjack", status="dev",
        media="cover",
        tagline="Twenty-one, drawn steel.",
        one="Blackjack reimagined as a fantasy battler — commanders, relics, and the bravest question in cards: Rally or Charge?",
        tags=["Card Battler", "Roguelike", "Fantasy"],
        desc=[
            "Kingdom Blackjack takes the most familiar card game in the world and marches it onto a fantasy battlefield. Face down enemy commanders where every hand is an exchange of blows — and going bust hurts more than your pride.",
            "Build around commander kits with their own styles, stack relics that bend the rules of the table, and manage armor, status effects, and damage-over-time while you decide, again and again, whether to Rally or Charge.",
        ],
        shots=["splash.jpg"],
    ),
    dict(
        slug="kingdom-sweeper", name="Kingdom Sweeper", status="dev",
        media="cover",
        tagline="Sweep the field. Bend the odds.",
        one="A fantasy minesweeper roguelike — bank Glory to meet each quota, then stack charm cards to cheat fate.",
        tags=["Minesweeper Roguelike", "Charm Cards", "Fantasy"],
        desc=[
            "Kingdom Sweeper is minesweeper the way a court wizard would play it. Sweep the field tile by tile, bank Glory to meet each round's quota, and try not to wake what's sleeping under the flags.",
            "Between rounds, recruit Balatro-style charm cards that bend the odds in your favor — then push deeper, where the quotas get greedier and the fields get meaner.",
        ],
        shots=[],
    ),
    dict(
        slug="sourcewar", name="SourceWar", status="dev",
        media="cover",
        tagline="Three powers. One layer beneath reality.",
        one="A real-time strategy war fought in the computational bedrock under existence — three civilizations, one contested layer, up to eight commanders.",
        tags=["Real-Time Strategy", "Mac", "2\u20138 Player LAN"],
        desc=[
            "Beneath simulated existence lies the foundational layer — and three civilizations mean to own it. The Court of the Sleeping King guards it as nature's deepest root. The Kingdom of the Holy Order calls it Hell and burns to cleanse it for Aurelia. The Syndicate sees the Singularity, and the end of its long hunt for technical omniscience.",
            "Nothing down here is given freely. Energy is channeled from passive beings; Materia is torn from the aggressive monsters roaming the deep. Every economy in SourceWar is something taken from something living.",
            "Battlefields from skirmish-tight to sprawling, built for two to eight commanders over LAN — free-for-all or team war — plus local skirmish against the AI.",
        ],
        shots=[],
    ),
    dict(
        slug="spellbash-td", name="Spellbash TD", status="dev",
        media="cover",
        tagline="Free placement. True 3D. No safe lane.",
        one="A fantasy tower defense on hand-authored 3D maps where roads duck under bridges and cross back over.",
        tags=["Tower Defense", "True-3D Maps", "Campaign"],
        desc=[
            "Spellbash TD is a fantasy tower defense with free tower placement on true-3D, hand-authored maps — roads duck under bridges and cross back over them, and your kill zones have to respect it.",
            "Fight through a campaign that keeps introducing towers, branching upgrades, and gem sockets faster than you can settle into a favorite. Light zones recolor the battlefield, commander loadouts reshape your options, and the bestiary keeps sending things your current build wasn't built for.",
        ],
        shots=[],
    ),
    dict(
        slug="spellbash", name="Spellbash", status="dev",
        media="cover",
        tagline="One wizard becomes an army.",
        one="A multiplier-gate lane runner done right — sprint the lane, stack casters through power gates, blast the horde.",
        tags=["Lane Runner", "Roguelike Meta", "Fantasy"],
        desc=[
            "You know the fake-ad soldier game? Spellbash is that game, real, fantasy, and actually fun. Sprint your wizard down the lane, pass the right power gates, and grow a crowd of casters auto-blasting the monster horde ahead.",
            "A roguelike meta layer wraps every run, so the choices between gates matter as much as the reflexes during them.",
        ],
        shots=[],
    ),
    dict(
        slug="spite-and-steel", name="Spite & Steel", status="dev",
        media="cover",
        tagline="Every wound feeds the grudge.",
        one="A fantasy card battler of gold, mana, and lanes — with Spite that grows when your commander bleeds.",
        tags=["Card Battler", "Duel vs AI", "Fantasy"],
        desc=[
            "Spite & Steel is a fantasy card battler fought as a duel of commanders. You and your opponent recruit allies, stockpile gold, channel fleeting mana, and position your forces between front and rear lanes.",
            "And then there's Spite — a grudge that only grows when the enemy draws your commander's blood. Nurse it well and it repays every drop.",
        ],
        shots=[],
    ),
    dict(
        slug="looseleaf-labyrinth", name="Looseleaf Labyrinth", status="dev",
        media="cover",
        tagline="A dungeon drawn in pencil.",
        one="A solo D&D-like dungeon crawl played on a living pencil-and-paper tabletop. Roll the d20. Pick a tab. Pretend it matters.",
        tags=["Dungeon Crawler", "Tabletop", "Solo RPG"],
        desc=[
            "Looseleaf Labyrinth is a solo D&D-like dungeon crawler played on a living pencil-and-paper tabletop. The dungeon is sketched in graphite on looseleaf, the d20 rattles in a real dice tray, and your fate is an eraser smudge away.",
            "Delve through hand-drawn modules like The Graphite Depths, manage your character sheet like it's due Monday, and enjoy a dungeon master with a very dry sense of humor.",
        ],
        shots=[],
    ),
    dict(
        slug="you-cannot-go-back", name="You Cannot Go Back", status="dev",
        media="cover",
        tagline="The world forgets. You do not.",
        one="A forward-only journey. There is no backtracking — you only get to choose how to continue.",
        tags=["Adventure", "Forward-Only", "Atmospheric"],
        desc=[
            "You Cannot Go Back is built on a single, unbreakable rule: the player never goes backward. The world only opens forward, and everything you pass is gone for good.",
            "There is no backtracking because life has no backtracking. The world forgets. You do not.",
        ],
        shots=["titlescreen.jpg"],
    ),
    dict(
        slug="shorewood-days", name="Shorewood Days", status="dev",
        media="cover",
        tagline="Slow days. Small mysteries.",
        one="A cozy beach-house life & mystery game set in the seaside village of Shorewood.",
        tags=["Cozy", "Life Sim", "Mystery"],
        desc=[
            "Shorewood Days is a cozy beach-house life game set in the seaside village of Shorewood — slow mornings, salt air, neighbors with routines worth learning.",
            "But Shorewood keeps its secrets the way small towns do: politely, and not forever. Settle in, and start noticing.",
        ],
        shots=[],
    ),
    dict(
        slug="yahiko-no", name="Yahiko, NO!", status="dev",
        media="cover",
        tagline="The cat is not sorry.",
        one="A cozy, chaotic domestic-disaster arcade roguelike. Mom catches, Yahiko the Siamese weaponizes gravity.",
        tags=["Arcade Roguelike", "Cozy Chaos", "Cat Physics"],
        desc=[
            "Yahiko, NO! is a cozy, chaotic domestic-disaster arcade roguelike. Mom scrambles to catch the good objects and dodge the bad ones while Yahiko the Siamese calmly, methodically weaponizes gravity from the shelf above.",
            "Between rooms, redecorate the shelves to bend the rules of the chaos — because you can't stop Yahiko. You can only plan around him.",
        ],
        shots=[],
    ),
    dict(
        slug="rats", name="Resurrected as the System?!", status="dev",
        media="cover",
        tagline="You're not the hero. You're the System.",
        one="An 8-bit, NES-era RPG with a twist: you were isekai'd as the System itself. Recruit heroes. Manage them. Nag them to victory.",
        tags=["Retro RPG", "8-Bit", "Isekai"],
        desc=[
            "Resurrected as the System?! (RATS) is an 8-bit, NES-era style RPG in the vein of classic Final Fantasy — except you weren't reborn as the hero. You were reborn as the System itself.",
            "You have no body. You cannot swing a sword. What you can do is recruit adventurers, manage their gear and gold, and talk them into defeating the Demon King. Somehow, that's harder.",
        ],
        shots=[],
    ),
    dict(
        slug="unearth", name="Unearth", status="dev",
        media="cover",
        tagline="Descend into the dark.",
        one="A low-poly dungeon delver — torchlight, tumbled stone, and something purple glowing at the bottom of the stairs.",
        tags=["Dungeon Delver", "Low-Poly", "Action"],
        desc=[
            "Unearth is a low-poly dungeon delver about going down. Torch in hand, you descend room by handcrafted room through shifting biomes of tumbled stone — toward the purple glow that should probably be left alone.",
            "Unearth is early in development, and we're excited about where it's headed.",
        ],
        shots=[],
    ),
]

# Shared listings for the studio homepage and PushPop Apps.
APPS = [
    dict(
        slug="fireside", name="Fireside", status="soon", href="/fireside/",
        media="branded", background="hero.jpg", logo="/fireside/title.png",
        logo_style="width:65%; margin-right:28%",
        one="Choose an AI narrator and shape an illustrated story, solo or with friends. Decide what your character says and does, then hear how the story unfolds. Play the full version now at firesidestories-ai.com.",
        website="firesidestories-ai.com",
        captions={
            "shot-1.jpg": "Fireside story worlds",
            "shot-2.jpg": "Fireside dialogue choices",
            "shot-3.jpg": "Fireside visual novels and narration",
            "shot-4.jpg": "Fireside multiplayer adventures",
            "shot-5.jpg": "Fireside character relationships",
        },
        tags=["Interactive Fiction", "18+", "iPhone", "Web"],
    ),
    dict(
        slug="rawk", name="RAWK", status="out", href="/rawk/",
        store="https://apps.apple.com/app/id6846864417",
        media="branded", background="hero.webp", logo="/assets/games/rawk/logo.webp",
        art="/apps/band.webp",
        logo_style="width:58%; align-self:flex-end; margin-bottom:5%",
        one="Split a song into separate tracks, mute the lead guitar, loop a tricky riff and record your own solo. Vote on songs with your band, share setlists and chord charts, and much, much more. Invited musicians can use the full version now at rawkapp.com.",
        website="rawkapp.com",
        captions={
            "shot-1.jpg": "RAWK rehearsal dashboard",
            "shot-2.jpg": "RAWK practice mixer",
            "shot-3.jpg": "RAWK guitar fretboard",
            "shot-4.jpg": "RAWK band setlist",
            "shot-5.jpg": "RAWK rehearsal calendar",
        },
        tags=["Backing Tracks", "Setlists", "iPhone", "Web"],
    ),
    dict(
        slug="greener", name="Greener", status="soon", href="https://pushpopapps.com/#greener",
        website="greenerworkout.com",
        media="branded", background="life-tree.webp", logo="/assets/games/greener/logo.svg",
        logo_style="width:88%; margin-top:8%; filter:drop-shadow(0 2px 2px #fffde8b3)", icon="/assets/games/greener/icon.webp",
        one="Hatch your first egg right away and raise a creature that grows with every workout. Track your lifts, hit your protein goals and pick fruit from your Life Tree to feed your new friend.",
        catalog_link="More on PushPop Apps →",
        details=[
            "Hatch your first egg as soon as you start. Plan workouts, log sets and track protein to grow fruit on your Life Tree and feed your creature.",
            "Invite a friend to fight the weekly boss together. With enough hits across two training days, you can both earn the Diamond trophy.",
            "Connect Apple Health to count Apple Watch workouts, too. Coming soon to iPhone for $2.99 in the U.S.",
        ],
        card_shots=["shot-01-calendar.webp", "shot-03-protein.webp", "shot-06-creature-growth.webp"],
        captions={
            "shot-01-calendar.webp": "Greener calendar with planned lifts, rest days and a 21-workout streak",
            "shot-02-workout.webp": "Two bench press sets at 135 pounds and a running rest timer",
            "shot-03-protein.webp": "Daily protein tracker with 101 of 125 grams logged and six favorite foods",
            "shot-04-progress.webp": "Monthly progress with 21 workouts and a 15-pound increase in bench press weight",
            "shot-05-life-tree.webp": "Splash the otter, Ember the lion and Rocky the ram under the Life Tree at sunset",
            "shot-06-creature-growth.webp": "Rocky the Boulderam under a canyon arch at 92% growth with three types of fruit to eat",
            "shot-07-collection.webp": "Splash in a coral reef, Ember at a volcano and Rocky in a canyon, with an egg ready to hatch",
            "shot-08-apple-health.webp": "Optional Apple Health connection and sharing settings",
            "shot-09-watch-workout.webp": "A 32-minute Apple Watch run on the calendar alongside daily protein",
        },
        tags=["Workouts", "Protein", "Creatures", "iPhone"],
    ),
]

STATUS = {
    "out": ("Out Now!", "out"),
    "soon": ("Coming Soon!", "soon"),
    "dev": ("In Development", "dev"),
}


def store_btn(g, cls="try-btn"):
    """App Store link for released games and apps with a store URL."""
    url = g.get("store")
    return f'<a class="{cls}" href="{url}"> Download on the App Store</a>' if url else ""

def asset_v(path):
    """?v=<hash8> so an updated image always gets a fresh URL (no stale caches)."""
    import hashlib
    p = f"{ROOT}{path}"
    try:
        return f"{path}?v={hashlib.sha1(open(p, 'rb').read()).hexdigest()[:8]}"
    except OSError:
        return path


def hero_bg(slug):
    """the hero's own background colour, so the full-width banner reads seamless"""
    from PIL import Image
    import glob
    f = glob.glob(f"{ROOT}/assets/games/{slug}/hero.*")
    if not f:
        return "#0d0d18"
    try:
        r, g, b = Image.open(f[0]).convert("RGB").getpixel((4, 4))
        return f"rgb({r},{g},{b})"
    except Exception:
        return "#0d0d18"


def discovered_shots(slug):
    """Screenshot files in the listing’s asset folder, sorted by name."""
    import glob
    d = f"{ROOT}/assets/games/{slug}"
    return sorted(os.path.basename(p) for ext in ("jpg", "png", "webp") for p in glob.glob(f"{d}/shot-*.{ext}"))


def esc(s):
    return html.escape(s, quote=True)


def asset_version(path):
    """Short content hash so browsers immediately pick up regenerated assets."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]

def head(title, desc, canon, og_image, css_prefix=""):
    style_version = asset_version(f"{ROOT}/style.css")
    script_version = asset_version(f"{ROOT}/site.js")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="google-site-verification" content="VbYNe3t9mxSbHY3nDKZhtOo-vyBzbAiuuZ9n2mIlkI4">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og_image}">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0a0a14">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;600;700;800&family=Nunito:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v={style_version}">
<script src="/site.js?v={script_version}" defer></script>
</head>
<body>
"""

def nav(active=""):
    def cls(k):
        return ' class="active"' if k == active else ""
    return f"""
<nav class="nav">
  <a class="brand" href="/">
    <img src="/assets/favicon.png" alt="">
    <span>PushPop <em>Interactive</em></span>
  </a>
  <div class="links">
    <a href="/#games"{cls('games')}>Games</a>
    <a href="https://pushpopapps.com/">Apps</a>
    <a href="/#about"{cls('about')}>About</a>
    <a href="/support.html"{cls('support')}>Support</a>
    <a href="/privacy.html"{cls('privacy')}>Privacy</a>
  </div>
</nav>
"""

def footer():
    return f"""
<footer>
  <div class="foot-inner">
    <div class="pp"><img src="/assets/pushpop_logo.png" alt="PushPop Interactive logo"></div>
    <div class="flinks">
      <a href="/#games">Games</a> ·
      <a href="https://pushpopapps.com/">Apps</a> ·
      <a href="{YOUTUBE}" rel="me">YouTube</a> ·
      <a href="/support.html">Support</a> ·
      <a href="/privacy.html">Privacy</a> ·
      <a href="mailto:{EMAIL}">Contact</a>
    </div>
    <div class="fine">© 2026 PushPop Interactive. All rights reserved.<br>All games designed &amp; built in-house.</div>
  </div>
</footer>
</body>
</html>
"""

def media(g, big=False):
    """Card / hero media block. Modes: cover, branded, blur, pad, icon."""
    slug, mode = g["slug"], g["media"]
    base = f"/assets/games/{slug}"
    hero_ext = "png" if os.path.exists(f"{ROOT}/assets/games/{slug}/hero.png") else "jpg"
    hero = f"{base}/hero.{hero_ext}"
    icon = f"{base}/icon.png"
    size = "big" if big else ""
    if mode == "branded":
        background = asset_v(f"{base}/{g['background']}")
        return (f'<div class="media" style="background: url({background}) center / cover">'
                f'<img class="contain" style="{g["logo_style"]}" src="{asset_v(g["logo"])}" alt="{esc(g["name"])} logo" loading="lazy"></div>')
    if mode == "cover":
        return f'<div class="media {size}"><img class="cover" src="{asset_v(hero)}" alt="{esc(g["name"])} key art" loading="lazy"></div>'
    if mode == "blur":
        return (f'<div class="media {size}"><img class="blurbg" src="{asset_v(hero)}" alt="" aria-hidden="true" loading="lazy">'
                f'<img class="contain" src="{asset_v(hero)}" alt="{esc(g["name"])} key art" loading="lazy"></div>')
    if mode == "pad":
        return f'<div class="media pad {size}"><img class="contain" src="{asset_v(hero)}" alt="{esc(g["name"])} logo" loading="lazy"></div>'
    # icon-only
    return (f'<div class="media {size}"><img class="blurbg" src="{asset_v(icon)}" alt="" aria-hidden="true" loading="lazy">'
            f'<img class="appicon" src="{asset_v(icon)}" alt="{esc(g["name"])} app icon" loading="lazy"></div>')

def badge(g):
    label, k = STATUS[g["status"]]
    if g["status"] == "soon" and "iPhone" in g["tags"] and g in APPS:
        label = "iPhone · Coming Soon!"
    return f'<span class="badge {k}">{label}</span>'

def chips(g):
    tags = [f"<span>{esc(t)}</span>" for t in g["tags"]]
    if g["tags"][-2:] == ["iPhone", "Web"]:
        tags[-2:] = ['<div style="display:flex;gap:inherit">' + "".join(tags[-2:]) + "</div>"]
    return '<div class="chips">' + "".join(tags) + "</div>"

# ---------- index ----------

def has_demo(slug):
    return (os.path.exists(f"{ROOT}/play/{slug}/index.html")
            or os.path.exists(f"{ROOT}/play/{slug}.html"))


def description(item):
    copy = esc(item["one"])
    if item.get("website"):
        domain = esc(item["website"])
        nowrap = ";white-space:nowrap" if item["slug"] == "fireside" else ""
        link = f'<a href="https://{domain}/" style="position:relative;z-index:3;color:#ffc16e;text-decoration:underline;text-underline-offset:3px{nowrap}">{domain}</a>'
        copy = copy.replace(domain, link, 1)
    return copy


def build_apps():
    """Produce the standalone app catalog from the same records as the studio homepage."""
    listings = []
    for app in APPS:
        slug, name = app["slug"], esc(app["name"])
        images = discovered_shots(slug)
        icon = app.get("icon", app["href"] + "icon.png")
        logo = ""
        if app.get("details"):
            website = esc(app.get("website", ""))
            title = f'<a href="https://{website}/">{name}</a>' if website else name
            logo = f'<img class="wordmark" src="{SITE + asset_v(app["logo"])}" alt="">'
            copy = "".join(f'<p class="description">{esc(p)}</p>' for p in app["details"])
            copy = f'<div class="details">{copy}</div>'
            gallery_class = "open-gallery" if website else "more open-gallery"
            action = f'<button type="button" class="{gallery_class}">View all {len(images)} screenshots <span aria-hidden="true">→</span></button>'
            if website:
                action = f'<a class="more" href="https://{website}/">{website} <span aria-hidden="true">↗</span></a>\n            ' + action
        else:
            detail = SITE + app["href"]
            title = f'<a href="{detail}">{name}</a>'
            copy = f'<p class="description">{description(app)}</p>'
            action = f'<a class="more" href="{detail}" aria-label="Learn more about {name}">Learn more <span aria-hidden="true">→</span></a>'
        art = app.get("art", f"/assets/games/{slug}/{app['background']}")
        gallery = ""
        if images:
            captions = app.get("captions", {})
            previews = []
            for i, shot in enumerate(images, 1):
                src = SITE + asset_v(f"/assets/games/{slug}/{shot}")
                alt = esc(captions.get(shot, f"{app['name']} screenshot {i}"))
                previews.append(f'<a href="{src}" aria-label="Enlarge {alt}"><img src="{src}" alt="{alt}"></a>')
            gallery = f'<div class="previews" aria-label="{name} screenshots" role="group">{"".join(previews)}</div>'
        store = store_btn(app, "download")
        category = " · ".join(esc(tag) for tag in app["tags"]).replace("iPhone · Web", '<span style="white-space:nowrap">iPhone · Web</span>')
        listings.append(f'''    <article id="{slug}">
      <div class="summary">
        <div class="art">
          <img src="{SITE + asset_v(art)}" alt="">{logo}
          {badge(app)}
        </div>
        <div class="copy">
          <div class="title">
            <img src="{SITE + asset_v(icon)}" alt="" width="60" height="60">
            <div><h2>{title}</h2>
            <p class="category">{category}</p></div>
          </div>
          {copy}
          <div class="actions">{store}
            {action}
          </div>
        </div>
      </div>
      {gallery}
    </article>''')
    with open(f"{ROOT}/tools/apps_template.html") as template:
        return template.read().replace("<!-- APP LISTINGS -->", "\n".join(listings))


def build_index():
    cards = ""
    # Featured releases and upcoming games, then apps and the remaining games.
    PINNED = ["orbcrash", "neonomaly", "ornithopter", "noceternal", "domainwar"]
    pinned = [g for s in PINNED for g in GAMES if g["slug"] == s]
    rest = [g for g in GAMES if g["slug"] not in PINNED]
    ordered = pinned + APPS + [g for g in rest if has_demo(g["slug"])] + [g for g in rest if not has_demo(g["slug"])]
    for g in ordered:
        try_btn = ""
        if os.path.exists(f"{ROOT}/play/{g['slug']}/index.html"):
            try_btn = f"""
          <a class="try-btn" href="/play/{g['slug']}/">\u25b6 Try it now!</a>"""
        elif os.path.exists(f"{ROOT}/play/{g['slug']}.html"):
            try_btn = f"""
          <a class="try-btn" href="/play/{g['slug']}.html">\u25b6 Try it now!</a>"""
        elif g.get("catalog_link"):
            try_btn = f'<a class="try-btn" href="{g["href"]}">{esc(g["catalog_link"])}</a>'
        shots = g.get("card_shots") or discovered_shots(g["slug"])[:3]
        shots_row = ""
        if len(shots) >= 2:
            from PIL import Image
            with Image.open(f"{ROOT}/assets/games/{g['slug']}/{shots[0]}") as im:
                landscape = im.width > im.height
            cls = "card-shots landscape" if landscape else "card-shots"
            base = f"/assets/games/{g['slug']}/"
            captions = g.get("captions", {}) if g in GAMES or g.get("card_shots") else {}
            imgs = "".join(f'<img src="{asset_v(base + s)}" alt="{esc(captions.get(s, ""))}" loading="lazy">' for s in shots)
            shots_row = f"""
          <div class="{cls}">{imgs}</div>"""
        href = g.get("href", f"/games/{g['slug']}.html")
        anchor = f' id="{g["slug"]}" style="scroll-margin-top:90px"' if g.get("catalog_link") else ""
        cards += f"""
      <div class="card"{anchor}>
        <a class="card-hit" href="{href}" aria-label="{esc(g['name'])}"></a>
        <div class="media-wrap">{media(g)}{badge(g)}</div>
        <div class="card-body">
          <h3>{esc(g['name'])}</h3>
          <p>{description(g)}</p>{shots_row}
          {chips(g)}{store_btn(g)}{try_btn}
        </div>
      </div>"""

    body = f"""{nav()}
<header class="hero">
  <div class="hero-inner">
    <img class="hero-logo" src="/assets/pushpop_logo.png" alt="PushPop Interactive" width="360">
    <h1>Juicy little games,<br><span class="grad">made with far too much care.</span></h1>
    <p class="sub">PushPop Interactive is an indie game studio making bright, tactile,
    delightfully juicy games for iOS, Mac, and PC. We bring the same playful touch to our apps for iPhone and the web.</p>
    <div class="hero-cta">
      <a class="btn" href="#games">Browse games &amp; apps</a>
      <a class="btn ghost channel-link" href="{YOUTUBE}" rel="me">
        <svg aria-hidden="true" width="24" height="18" viewBox="0 0 24 18">
          <rect x="0" y="0.5" width="24" height="17" rx="5" fill="#ff0033"/>
          <path d="M10 5.4 16.2 9 10 12.6Z" fill="white"/>
        </svg>
        YouTube
      </a>
      <a class="btn ghost" href="mailto:{EMAIL}">Say hello</a>
    </div>
  </div>
</header>

<section id="games">
  <div class="wrap wide">
    <p class="eyebrow">The catalog</p>
    <h2 class="section-title">Games &amp; apps</h2>
    <p class="section-sub">Find a game to play today or take a peek at what’s coming next.</p>
    <div class="grid">{cards}
    </div>
  </div>
</section>

<section id="about">
  <div class="wrap narrow">
    <p class="eyebrow">The studio</p>
    <h2 class="section-title">Small studio. Big juice.</h2>
    <div class="about-card">
      <p>PushPop Interactive is an indie studio with a stubborn streak. Every title on this
      page — the design, the code, the art direction, the sound of an orb going
      <em>splorch</em> — is made in-house, and fussed over far longer than anyone would call
      reasonable.</p>
      <p>The house style: games that feel <strong>tactile</strong> and <strong>generous</strong>.
      Screens you want to touch, systems that reward one more run, and zero of the stuff that
      makes mobile games feel gross. Our offline games ship with <strong>no ads, no accounts, and no
      tracking</strong> — your progress lives on your device and nowhere else.</p>
      <p>Built with ❤️ (and Godot) for iOS, Mac, and PC.</p>
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap narrow center">
    <p class="eyebrow">Get in touch</p>
    <h2 class="section-title">We read every message</h2>
    <p class="section-sub">Questions, bug reports, fan mail, cat photos — all welcome.</p>
    <a class="btn" href="mailto:{EMAIL}">📬 {EMAIL.replace('@', '<wbr>@')}</a>
  </div>
</section>
{footer()}"""
    return head(
        "PushPop Interactive — Indie games and apps for iOS, Mac & PC",
        "Explore games and apps from PushPop Interactive. Play demos, browse screenshots and see what’s coming next.",
        f"{SITE}/", f"{SITE}/assets/pushpop_logo.png",
    ) + body

# ---------- game pages ----------

def build_game(g):
    label, _k = STATUS[g["status"]]
    slug = g["slug"]
    actions = []
    for url in (f"/play/{slug}/", f"/play/{slug}.html"):
        if os.path.isfile(f"{ROOT}{url}" + ("index.html" if url.endswith("/") else "")):
            actions.append(f'<a class="btn" href="{url}">▶ Try it now — playable sneak peek</a>')
            break
    if slug in SOUNDTRACKS:
        actions.append(f"""<a class="btn ghost soundtrack-link" href="https://www.youtube.com/watch?v={SOUNDTRACKS[slug]}"
       aria-label="Listen to the {esc(g['name'])} soundtrack on YouTube" style="display:inline-flex;align-items:center;gap:9px">
      <img src="/assets/youtube.svg" width="24" height="18" alt="">
      Listen to the soundtrack
    </a>""")
        try_row = '<div class="cta-row">\n    ' + '\n    '.join(actions) + '\n  </div>\n'
    elif actions:
        try_row = f'<div class="try-row">{actions[0]}</div>\n'
    else:
        try_row = ""
    prose = "".join(f"\n      <p>{esc(p)}</p>" for p in g["desc"])
    page_shots = discovered_shots(g["slug"]) or g["shots"]
    g = dict(g, shots=page_shots)
    shots = ""
    if g["shots"]:
        imgs = "".join(
            f'\n        <img src="{asset_v("/assets/games/" + g["slug"] + "/" + s)}" alt="{esc(g.get("captions", {}).get(s, g["name"] + " screenshot"))}" loading="lazy">'
            for s in g["shots"])
        shots = f"""
    <h2 class="shots-title">From the game</h2>
    <div class="shots">{imgs}
    </div>"""

    if g["status"] == "out":
        status_line = f"{g['name']} is out now on the App Store."
    elif g["status"] == "soon":
        status_line = f"{g['name']} is coming soon to the App Store."
    else:
        status_line = f"{g['name']} is in development at PushPop Interactive — it isn't on the App Store just yet."

    body = f"""{nav('games')}
<header class="game-hero" style="background:{hero_bg(g['slug'])}">
  {media(g, big=True)}
</header>

<div class="wrap page">
  <a class="crumb" href="/#games">← All games</a>
  <div class="title-row">
    <h1>{esc(g['name'])}</h1>
    {badge(g)}
  </div>
  <p class="tagline">{esc(g['tagline'])}</p>
  {chips(g)}
  {try_row}
  <div class="prose">{prose}
  </div>
  {shots}

  <div class="cta-card">
    <h2>{'Playing it? Tell us what you think.' if g['status']=='out' else ('Want to know the moment it lands?' if g['status']=='soon' else 'Curious about ' + esc(g['name']) + '?')}</h2>
    <p>{esc(status_line)} {'Questions, feedback, or found a bug?' if g['status'] == 'out' else 'Questions, feedback, or just want a launch heads-up?'} Drop us a line — we read every message.</p>
    <div class="cta-row">
      {store_btn(g, 'btn')}
      <a class="btn" href="mailto:{EMAIL}?subject={esc(g['name'])}">📬 Email the studio</a>
      <a class="btn ghost" href="/support.html">Support &amp; FAQ</a>
    </div>
  </div>
</div>
{footer()}"""
    og_ext = "png" if os.path.exists(f"{ROOT}/assets/games/{g['slug']}/hero.png") else "jpg"
    og = (f"{SITE}/assets/games/{g['slug']}/hero.{og_ext}" if g["media"] != "icon"
          else f"{SITE}/assets/games/{g['slug']}/icon.png")
    return head(
        f"{g['name']} — PushPop Interactive",
        f"{g['name']}: {g['one']}",
        f"{SITE}/games/{g['slug']}.html", og,
    ) + body

# ---------- support ----------

def build_support():
    game_links = "".join(
        f'\n      <a class="mini" href="/games/{g["slug"]}.html"><img src="{asset_v("/assets/games/" + g["slug"] + "/icon.png")}" alt="" loading="lazy"><span>{esc(g["name"])}</span></a>'
        for g in GAMES if os.path.exists(f"{ROOT}/assets/games/{g['slug']}/icon.png"))
    app_links = "".join(
        f'\n      <a class="mini" href="{app["href"]}"><img src="{asset_v(app.get("icon", app["href"] + "icon.png"))}" alt="" loading="lazy"><span>{esc(app["name"])}</span></a>'
        for app in APPS)
    body = f"""{nav('support')}
<div class="wrap page">
  <p class="eyebrow">PushPop Interactive</p>
  <h1>Support</h1>
  <p class="updated">We're a small studio and we read every message.</p>

  <div class="content-card">
    <h2>Get in touch</h2>
    <p>Have a question or found a bug? Tell us which game or app you’re using and what happened. We’ll get back to you as soon as we can.</p>
    <a class="big-email" href="mailto:{EMAIL}">📬 {EMAIL}</a>
  </div>

  <div class="content-card">
    <h2>Our apps</h2>
    <div class="minis">{app_links}
    </div>
    <h2>Our games</h2>
    <div class="minis">{game_links}
    </div>
  </div>

  <div class="content-card faq">
    <h2>Frequently asked</h2>
    <details>
      <summary>How is my game progress saved?</summary>
      <p>Progress is saved locally on your device. It isn't uploaded anywhere, so it stays private to you. Deleting the app removes it.</p>
    </details>
    <details>
      <summary>Do your games need an internet connection?</summary>
      <p>No. PushPop games play fully offline — no accounts, no ads, no connection required.</p>
    </details>
    <details>
      <summary>What’s coming to the App Store?</summary>
      <p>Orbcrash, Neonomaly, Ornithopter and <a href="https://apps.apple.com/app/id6846864417">RAWK</a> are out now on the App Store. Invited musicians can also use RAWK on the web. Fireside is available on the web and coming soon to iPhone.</p>
    </details>
    <details>
      <summary>I found a bug — what should I include?</summary>
      <p>Let us know what happened, what you expected, which game and your device model and iOS version. A screenshot or screen recording helps a lot.</p>
    </details>
    <details>
      <summary>Can I request a feature?</summary>
      <p>Absolutely. Some of our favorite ideas came from players. No promises — but every suggestion gets read.</p>
    </details>
  </div>
</div>
{footer()}"""
    return head(
        "Support — PushPop Interactive",
        "Get help with any PushPop Interactive game or app. Contact the studio, report bugs, and read frequently asked questions.",
        f"{SITE}/support.html", f"{SITE}/assets/pushpop_logo.png",
    ) + body

# ---------- privacy ----------

def build_privacy():
    body = f"""{nav('privacy')}
<div class="wrap page">
  <p class="eyebrow">PushPop Interactive</p>
  <h1>Privacy Policy</h1>
  <p class="updated">Last updated July 2026 · Applies to PushPop Interactive offline games, including Orbcrash. Fireside and RAWK have separate privacy notices.</p>

  <div class="content-card">
    <p><strong>Using Fireside?</strong> Read the <a href="/fireside/privacy.html">Fireside Privacy Notice</a> for account storage, AI processing and sharing choices.</p>
    <p><strong>Using RAWK?</strong> Read the <a href="/rawk/privacy.html">RAWK Privacy Policy</a> for details about accounts, backups and recordings.</p>
    <h2>The short version for our offline games</h2>
    <p><strong>These offline games do not collect, store, transmit, or share any personal data.</strong> None at all.</p>

    <h2>No tracking, no accounts, no ads</h2>
    <p>These offline games have no accounts, no analytics, no advertising, and no tracking of any kind.
    They do not connect to the internet, so nothing you do in our apps ever leaves your device.</p>

    <h2>Your game progress</h2>
    <p>Your game progress is saved only in local storage on your own device. If you delete an app, that data is removed with it.</p>

    <h2>Nothing to request or delete</h2>
    <p>Because we collect no data, there is nothing to request, export, delete, or opt out of.</p>

    <h2>Changes to this policy</h2>
    <p>If a future game ever works differently, we'll update this page and say so plainly before it ships.</p>

    <h2>Questions?</h2>
    <p>If you have any questions about this policy, contact us at
      <a class="big-email" href="mailto:{EMAIL}">📬 {EMAIL}</a>
    </p>
  </div>
</div>
{footer()}"""
    return head(
        "Privacy Policy — PushPop Interactive",
        "Privacy for PushPop Interactive offline games. Fireside and RAWK have separate privacy notices.",
        f"{SITE}/privacy.html", f"{SITE}/assets/pushpop_logo.png",
    ) + body

# ---------- 404 ----------

def build_404():
    body = f"""{nav()}
<div class="wrap page center" style="padding-top:96px;">
  <h1 style="font-size:64px;">4🫧4</h1>
  <p class="tagline">That page burst, chained, and vanished.</p>
  <p><a class="btn" href="/">Back to the studio</a></p>
</div>
{footer()}"""
    return head("Page not found — PushPop Interactive",
                "That page burst, chained, and vanished.",
                f"{SITE}/404.html", f"{SITE}/assets/pushpop_logo.png") + body

# ---------- write ----------

os.makedirs(f"{ROOT}/games", exist_ok=True)
with open(f"{ROOT}/apps/index.html", "w") as f: f.write(build_apps())
with open(f"{ROOT}/index.html", "w") as f: f.write(build_index())
with open(f"{ROOT}/support.html", "w") as f: f.write(build_support())
with open(f"{ROOT}/privacy.html", "w") as f: f.write(build_privacy())
with open(f"{ROOT}/404.html", "w") as f: f.write(build_404())
for g in GAMES:
    with open(f"{ROOT}/games/{g['slug']}.html", "w") as f: f.write(build_game(g))

# Keep old bookmarks working after the game's rename.
with open(f"{ROOT}/games/returnity.html", "w") as f:
    f.write("""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brightbarrow — PushPop Interactive</title>
<link rel="canonical" href="https://pushpopgames.com/games/brightbarrow.html">
<meta http-equiv="refresh" content="0;url=/games/brightbarrow.html">
</head>
<body><p>This game is now <a href="/games/brightbarrow.html">Brightbarrow</a>.</p></body>
</html>
""")

print("wrote", 6 + len(GAMES), "pages")
