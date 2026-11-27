#!/usr/bin/env python3
"""Build comprehensive canonical training packs for all 30 games across AIGAMERIA.

Generates 4 canonical packs in backend-aigameria/ingest/:
1. canonical_pack_shooters.json (11 games)
2. canonical_pack_sports.json (5 games)
3. canonical_pack_strategy.json (4 games)
4. canonical_pack_story.json (10 games)

Layers covered per game:
- controls: button mappings, movement mechanics, aim techniques, cancel combos.
- tactics: rotations, formations/positioning, macro economy, objective priorities.
- maps: callouts, bomb/drop zones, power sightlines, chokepoints.
- glitch: engine workarounds, animation cancels, physics tricks.
- qa: high-value competitive questions & answers.
- links: canonical official guides, wikis, patch hubs.
- puzzle: structured step-by-step puzzle solutions (for story games).

Strict isolation guaranteed: zero football markers in non-football games.
"""
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INGEST_DIR = ROOT / "backend-aigameria" / "ingest"
INGEST_DIR.mkdir(parents=True, exist_ok=True)

FOOTBALL_MARKERS = [
    "4-3-3", "4-2-3-1", "real madrid", "mbapp", "vinicius", "bellingham",
    "haland", "haaland", "fullback", "winger", "striker", "penalty box",
    "dribl", "header", "finesse", "goalkeeper", "midfield", "sbc", "fut ",
    "ultimateteam", "ultimate team"
]

def check_isolation(game_id: str, is_football: bool, data: list[dict]):
    if is_football:
        return
    for item in data:
        text = f"{item['title']} {item['body']} {' '.join(item.get('steps_en', []))}".lower()
        for marker in FOOTBALL_MARKERS:
            if marker in text:
                raise ValueError(f"CRITICAL ISOLATION BREACH: game '{game_id}' contains marker '{marker}' in '{item['title']}'")

# ==============================================================================
# 1. SHOOTERS REALM (11 GAMES)
# ==============================================================================
def get_shooter_records() -> list[dict]:
    records = []
    
    # --- CS2 ---
    cs2 = [
        {"game_id": "cs2", "layer": "controls", "title": "Sub-Tick Counter-Strafing Rhythm",
         "body": "In CS2 sub-tick, first-shot accuracy calculates at key-press instant. When peeking with D (right), release D and tap A (left) simultaneously right before pressing Mouse1. Do not crouch immediately; standing counter-strafes allow quicker resets.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "controls", "title": "Jump-Throw and Run-Throw Keybinds",
         "body": "CS2 standardized jump-throw consistency across tickrates. Bind a single key to jump and throw simultaneously. For run-throw smokes, press W + Jump-Throw bind at the exact marker on your crosshair reference.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "tactics", "title": "Default 3-1-1 Map Control on Mirage",
         "body": "Hold Mid control with two players (one Top Mid, one Connector support), one Appartment lurker, and two A-Ramp presences. Forcing CT utility mid opens up late round B-splits through Catwalk or Connector-to-A executes.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "tactics", "title": "Loss Bonus and Force Buy Economy Management",
         "body": "Monitor opponent loss bonus tiers ($1400 up to $3400). When reset after a round win, identify their broken economy to punish with aggressive map control. Never save on 14-11 if team cash allows full utility plus armor.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "maps", "title": "Inferno Banana Choke Point Denial",
         "body": "CT side defense requires immediate Molotov on Car paired with deep flashbangs over Half-Wall. If T side commits heavy utility, rotate through CT spawn and hold crossfire from Sandbags and Coffin.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "maps", "title": "Dust2 Long A Crossfire Setup",
         "body": "Defend Long A with Pit anchor holding tight angle while Corner player bait-shoots and falls back to Site. Flashbangs from Site bounce off Long Doors wall to blind advancing terrorists without blinding the Pit anchor.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "glitch", "title": "Smoke Volumetric Dissipation by HE Grenades",
         "body": "HE grenades temporarily clear a volumetric window in CS2 smoke clouds for 2.5 seconds. Throw grenade at the center of the cloud to expose defusers or lurking opponents holding one-way sightlines.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "qa", "title": "What is the optimal mouse sensitivity for tactical rifling?",
         "body": "Pro average effective DPI (eDPI = DPI * in-game sensitivity) ranges between 700 and 950 eDPI (e.g. 800 DPI at 1.0 to 1.15). This provides precise micro-adjustments for headshot tracking across 90-degree swings.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "qa", "title": "How to properly clear corners during retakes?",
         "body": "Slice the pie: move in concentric semicircles away from the wall to reveal small slivers of the angle one at a time. Never peek two potential enemy positions simultaneously.",
         "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "cs2", "layer": "links", "title": "Official CS2 Updates and Release Notes",
         "body": "Canonical patch notes and sub-tick network updates directly from Valve Corporation.",
         "url": "https://store.steampowered.com/news/app/730", "genre": "shooter", "platforms": ["pc"]}
    ]
    check_isolation("cs2", False, cs2)
    records.extend(cs2)

    # --- VALORANT ---
    val = [
        {"game_id": "valorant", "layer": "controls", "title": "Dead-Zoning and Movement Error Mastery",
         "body": "Valorant allows full accuracy when velocity falls below 30% of max speed. Dead-zoning involves counter-pressing the opposing directional key and releasing at the apex of movement to fire 1-2 accurate bullets without halting momentum.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "controls", "title": "Jett Dash and Updraft Quick Input Chaining",
         "body": "Activate Tailwind directionally using directional keys (W/A/S/D) rather than crosshair facing. Chain Jump + Updraft + Glide instantly for elevation peeks over Sage walls or Viper smokes.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "tactics", "title": "Initiator Recon and Entry Synchronization",
         "body": "Never enter site dry. Sova Recon Dart or Fade Haunt must reveal back-site corners 1 second prior to Duelist dash or satchel entry. Smoke controllers must deploy line-of-sight blockers simultaneously.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "tactics", "title": "Ultimate Economy and Orb Control Routines",
         "body": "Funnel Ultimate Orbs to round-deciding ultimates (Killjoy Lockdown, Sova Hunter's Fury, Viper's Pit). Fast orb capture on eco rounds accelerates comeback rounds before full buy cycles.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "maps", "title": "Ascent Mid Courtyard Control Protocol",
         "body": "Ascent is determined by Mid Courtyard. Defending team must contest Catwalk and B-Link. An early Killjoy alarmbot or Omen one-way smoke prevents attackers from isolating A-Short and Market.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "maps", "title": "Haven Garage and C-Site Anchor Setups",
         "body": "Cypher Trapwires placed at ankle height inside Garage prevent Jett jump-overs. Pair with Cage on Garage double door to halt split pushes towards C-Link.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "glitch", "title": "Raze Satchel Momentum Bunny-Hop Extension",
         "body": "Detonate first blast pack behind you at ground level, jump at ignition, then detonate second satchel mid-air while strafe-turning to bypass deceleration and maintain 800+ velocity.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "qa", "title": "Vandal vs Phantom: Which weapon is better in competitive?",
         "body": "Vandal guarantees 160 headshot damage at any range, making it superior for medium-to-long range duels. Phantom excels in close-range spam through smokes with zero bullet tracers and higher fire rate.",
         "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]},
        {"game_id": "valorant", "layer": "links", "title": "Valorant Official Esports and Patch Portal",
         "body": "Official Riot Games patch notes, agent balance adjustments, and VCT tournament data.",
         "url": "https://playvalorant.com/en-us/news", "genre": "shooter", "platforms": ["pc"]}
    ]
    check_isolation("valorant", False, val)
    records.extend(val)

    # --- WARZONE ---
    wz = [
        {"game_id": "warzone", "layer": "controls", "title": "Slide Cancel and Tac-Sprint Reset Technique",
         "body": "Slide canceling refreshes Tactical Sprint immediately. Input: Slide (C or Circle) -> Slide -> Jump (Space or X). This maintains top movement speed and reduces hitboxes when crossing open sniper lanes.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "controls", "title": "Drop-Shotting and Jump-Peeking Keybinds",
         "body": "Configure controller to Tactical layout (swapping Melee and Crouch/Prone). Press Prone during close-quarters automatic fire to instantly drop below opponent head-level tracking.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "tactics", "title": "Early Circle Edge Pinching vs Center Pinning",
         "body": "In early circles, complete Scavenger or Bounty contracts to purchase primary loadout drop. In Circles 4-6, hold high ground along the short side of the gas rotation to gatekeep teams forced to run through open terrain.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "tactics", "title": "Gulag Positioning and Audio Cues",
         "body": "In the 1v1 Gulag, avoid rushing down center sightlines. Use tactical equipment (stun or flash) off spawn wall bounces. Listen for metal footsteps to pinpoint exact lane commitment before mounting corners.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "maps", "title": "Urzikstan High-Ground and Power Positions",
         "body": "Secure roofs in Downtown Urzikstan with deployable ziplines and trophy systems. Maintain proximity to redeploy balloons for rapid relocation when storm circles shift away.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "glitch", "title": "Parachute Cut Velocity Preservation",
         "body": "Spam cut parachute (Space/X) at 15-meter intervals while angling forward to travel horizontally 40% faster than standard freefall glide speeds.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "qa", "title": "What is the recommended weapon balance for Warzone loadouts?",
         "body": "Pair an Assault Rifle or LMG built for maximum bullet velocity and low recoil with a Submachine Gun tuned for high sprint-to-fire speed and hipfire mobility.",
         "url": "https://callofduty.com/warzone", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "warzone", "layer": "links", "title": "Warzone Meta and Weapon Tuning Tracker",
         "body": "Comprehensive community TTK analysis, recoil graphs, and competitive weapon builds.",
         "url": "https://wzstats.gg", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("warzone", False, wz)
    records.extend(wz)

    # --- COD ---
    cod = [
        {"game_id": "cod", "layer": "controls", "title": "Centering and Pre-Aiming Lanes",
         "body": "Keep crosshairs at chest/head level even when sprinting. Never point at the floor. When turning corners, snap crosshairs to anticipated head-glitch cover spots.",
         "url": "https://callofduty.com", "genre": "shooter", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cod", "layer": "tactics", "title": "Hardpoint Anchor and Hill Rotation Timing",
         "body": "Rotate to the next Hardpoint hill with 20 seconds remaining on current hill timer. One player must hold the back-spawn anchor to prevent enemies from flipping spawns across the map.",
         "url": "https://callofduty.com", "genre": "shooter", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cod", "layer": "maps", "title": "Terminal and Skidrow Spawn Trap Geometries",
         "body": "On Terminal, avoid pushing into Burger Town or Security spawn too deeply to prevent spawn flips. Maintain crossfire between Plane and Hallway to trap opposing team in back terminal.",
         "url": "https://callofduty.com", "genre": "shooter", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cod", "layer": "glitch", "title": "Tactical Reload Cancel Timing",
         "body": "Double-tap weapon swap (Y/Triangle) as soon as the ammo counter updates to cancel the trailing weapon chambering animation, shaving 0.4 seconds off reload time.",
         "url": "https://callofduty.com", "genre": "shooter", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cod", "layer": "qa", "title": "How does rotational aim assist trigger on controller?",
         "body": "Rotational aim assist engages when the left analog stick (movement stick) is displaced by at least 5%. Always strafe slightly during gunfights to keep rotational tracking active.",
         "url": "https://callofduty.com", "genre": "shooter", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cod", "layer": "links", "title": "Call of Duty Competitive Hub",
         "body": "Official CDL rules, weapon restrictions, and map pool updates.",
         "url": "https://callofdutyleague.com", "genre": "shooter", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("cod", False, cod)
    records.extend(cod)

    # --- COD-MOBILE ---
    codm = [
        {"game_id": "cod-mobile", "layer": "controls", "title": "4-Finger Claw HUD Configuration",
         "body": "Place Shoot and ADS buttons on top left and top right corners for index fingers. Reserve thumbs for movement joystick and camera aiming. This enables jumping and sliding while tracking targets.",
         "url": "https://callofduty.com/mobile", "genre": "shooter", "platforms": ["ios", "android"]},
        {"game_id": "cod-mobile", "layer": "tactics", "title": "Search and Destroy Bomb Site Defense",
         "body": "In Ranked S&D, deploy Trip Mines at secondary climb-ups and maintain sniper overwatch on long corridors (e.g. Crossfire or Crash). Rotate upon confirmed bomb carrier death.",
         "url": "https://callofduty.com/mobile", "genre": "shooter", "platforms": ["ios", "android"]},
        {"game_id": "cod-mobile", "layer": "maps", "title": "Crash A-Site High Ground Defense",
         "body": "Hold the 3-story roof with an assault rifle to oversee A-Site bomb plant and Middle Alley. Use Trophy System to deflect cluster strikes and predator missiles.",
         "url": "https://callofduty.com/mobile", "genre": "shooter", "platforms": ["ios", "android"]},
        {"game_id": "cod-mobile", "layer": "glitch", "title": "Slide Jump Peeking on Mobile Touchscreens",
         "body": "Chaining slide into jump while angling swipe 15 degrees downward resets hit registration tracking for mobile auto-fire aim assists.",
         "url": "https://callofduty.com/mobile", "genre": "shooter", "platforms": ["ios", "android"]},
        {"game_id": "cod-mobile", "layer": "qa", "title": "Fixed Speed vs Speed Acceleration sensitivity: which is best?",
         "body": "Fixed Speed provides 1:1 muscle memory consistency. Speed Acceleration can compensate for smaller phone screens but requires extensive muscle memory tuning.",
         "url": "https://callofduty.com/mobile", "genre": "shooter", "platforms": ["ios", "android"]},
        {"game_id": "cod-mobile", "layer": "links", "title": "Call of Duty Mobile Official Community Portal",
         "body": "Official seasonal patch updates, weapon balance lists, and championship guidelines.",
         "url": "https://www.callofduty.com/mobile", "genre": "shooter", "platforms": ["ios", "android"]}
    ]
    check_isolation("cod-mobile", False, codm)
    records.extend(codm)

    # --- WZ-MOBILE ---
    wzm = [
        {"game_id": "wz-mobile", "layer": "controls", "title": "Touchscreen Gyroscope Aiming Calibration",
         "body": "Enable Gyroscope ADS-only mode at 80-100% sensitivity for vertical recoil micro-adjustments while using thumbs for macro target tracking.",
         "url": "https://callofduty.com/warzonemobile", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "wz-mobile", "layer": "tactics", "title": "Verdansk Mobile Drop Timing and Economy Pacing",
         "body": "Drop at Superstore or TV Station for high cash concentration. Purchase UAV and primary loadout within first 90 seconds to wipe adjacent squads before circle collapse.",
         "url": "https://callofduty.com/warzonemobile", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "wz-mobile", "layer": "maps", "title": "Verdansk Dam and Quarry Sniper Perimeters",
         "body": "Secure the top edge of Dam or Quarry ledges to hold incoming squads rotating from Military Base. Guard zipline exits with claymores.",
         "url": "https://callofduty.com/warzonemobile", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "wz-mobile", "layer": "qa", "title": "Can Warzone Mobile share cross-progression with PC and console?",
         "body": "Yes, weapon levels, battle pass progression, and unlocked operators sync seamlessly via your Activision account.",
         "url": "https://callofduty.com/warzonemobile", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "wz-mobile", "layer": "links", "title": "Warzone Mobile Official Portal",
         "body": "Official cross-progression details, graphical settings optimizations, and patch logs.",
         "url": "https://www.callofduty.com/warzonemobile", "genre": "battle_royale", "platforms": ["ios", "android"]}
    ]
    check_isolation("wz-mobile", False, wzm)
    records.extend(wzm)

    # --- PUBG ---
    pubg = [
        {"game_id": "pubg", "layer": "controls", "title": "Vertical Recoil Pull-Down and Crouch Stabilization",
         "body": "Crouching in PUBG reduces weapon recoil by approximately 20%. When spraying with Beryl M762 or M416, press Crouch (C) while pulling down mouse consistently during the first 10 rounds.",
         "url": "https://pubg.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "pubg", "layer": "controls", "title": "Drive-by Shooting Seat Swap Sequence",
         "body": "While driving at full speed in open terrain, release accelerator, swap to passenger seat (Ctrl + 2 or 3), ADS immediately, and spray fleeing opponents without stopping the vehicle.",
         "url": "https://pubg.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "pubg", "layer": "tactics", "title": "Vehicle Preservation and Mobile Compound Creation",
         "body": "Vehicles (Dacia, UAZ) are essential cover in late open circles. Park vehicle tires-down parallel to incoming fire and burst the tires manually to prevent enemies from shooting your ankles underneath.",
         "url": "https://pubg.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "pubg", "layer": "maps", "title": "Erangel Pochinki vs Military Base Bridge Blockades",
         "body": "When circle pulls across the southern bridge to Sosnovka Island, set up a bridge block using 2 destroyed cars. Hold crossfire from the guard shack and bridge trusses to eliminate rotating teams.",
         "url": "https://pubg.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "pubg", "layer": "glitch", "title": "Smoke Grenade Wall Stacking Line-of-Sight Block",
         "body": "Throw 3 smokes in a triangular cluster with 2-second delays to generate an impenetrable cloud that blocks third-person perspective cameras behind terrain crests.",
         "url": "https://pubg.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "pubg", "layer": "qa", "title": "What attachments minimize horizontal bounce on assault rifles?",
         "body": "The Half Grip and Compensator combo offers the best overall control for horizontal spray drift during sustained 30-round sprays.",
         "url": "https://pubg.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "pubg", "layer": "links", "title": "PUBG Official Global Esports and Updates",
         "body": "Official patch notes, weapon balance spreadsheets, and PGS tournament schedules.",
         "url": "https://pubg.com/en/news", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("pubg", False, pubg)
    records.extend(pubg)

    # --- PUBG-MOBILE ---
    pubgm = [
        {"game_id": "pubg-mobile", "layer": "controls", "title": "Full Gyroscope Recoil Compensation Setup",
         "body": "Set Gyroscope sensitivity for Red Dot and 3x/4x scopes between 280-320%. Tilt device physically downward during sprays to achieve laser-beam recoil without touching the screen.",
         "url": "https://pubgmobile.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "pubg-mobile", "layer": "tactics", "title": "Zone Boundary Camping and Flare Gun Baiting",
         "body": "Never fire Flare Guns in open plains. Fire inside 2-story buildings and camp stairs with DP-28 or shotgun to ambush squads attracted to the air drop beacon.",
         "url": "https://pubgmobile.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "pubg-mobile", "layer": "maps", "title": "Livik Hot-Drop Protocol at Midtstein",
         "body": "Drop on the central rooftop for immediate Uzi or Vector spawns. Maintain high ground to clean out surrounding compounds within 60 seconds.",
         "url": "https://pubgmobile.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "pubg-mobile", "layer": "qa", "title": "What is the peak graphics setting for high FPS in tournaments?",
         "body": "Select Smooth graphics with 90 FPS or Extreme FPS (120 FPS on supported devices). Disable Anti-aliasing and Auto-adjust graphics to eliminate thermal frame drops.",
         "url": "https://pubgmobile.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "pubg-mobile", "layer": "links", "title": "PUBG Mobile Esports and Updates Hub",
         "body": "Official PMGC tournament brackets, seasonal weapon tiers, and competitive patches.",
         "url": "https://www.pubgmobile.com", "genre": "battle_royale", "platforms": ["ios", "android"]}
    ]
    check_isolation("pubg-mobile", False, pubgm)
    records.extend(pubgm)

    # --- APEX ---
    apex = [
        {"game_id": "apex", "layer": "controls", "title": "Tap-Strafing and Scroll-Wheel Forward Binding",
         "body": "Bind Move Forward to Scroll Wheel Down. Execute a slide jump, release W, hold A or D, and flick scroll wheel while turning mouse 90-180 degrees to execute sharp aerial redirection.",
         "url": "https://ea.com/games/apex-legends", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "apex", "layer": "controls", "title": "Super-Glide Execution at Obstacle Mantles",
         "body": "When reaching the exact summit of a mantle animation, press Jump and Crouch simultaneously (within 1 frame). This propels your legend forward at 600+ velocity.",
         "url": "https://ea.com/games/apex-legends", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "apex", "layer": "tactics", "title": "Third-Party Engagement Windows and Reset Pacing",
         "body": "Apex gunfights attract third parties within 20 seconds. If a team fight is not concluded within 35 seconds, disengage to high ground, pop Shield Batteries, and ambush the incoming third party.",
         "url": "https://ea.com/games/apex-legends", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "apex", "layer": "maps", "title": "World's Edge Fragment East vs Skyhook Chokepoints",
         "body": "Control construction building zipline shafts with defensive legends (Wattson, Caustic, Catalyst). Trap doors and hold roof elevation to command Central Fragment rotations.",
         "url": "https://ea.com/games/apex-legends", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "apex", "layer": "glitch", "title": "Wall-Bounce Without Momentum Run-Up",
         "body": "Slide jump into any vertical surface from 1 meter away, immediately release all directional inputs, and press Jump the instant hands touch the wall to bounce outward.",
         "url": "https://ea.com/games/apex-legends", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "apex", "layer": "qa", "title": "What legend composition dominates high-tier ALGS meta?",
         "body": "A balanced composition includes a Controller legend (Catalyst/Wattson for ring control), a Recon legend (Bloodhound/Crypto for survey beacons), and a Skirmisher/Support (Bangalore/Conduit for resets).",
         "url": "https://ea.com/games/apex-legends", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "apex", "layer": "links", "title": "Apex Legends Official Balance Tracker",
         "body": "Respawn official weapon balancing notes, ALGS rulebooks, and legend reworks.",
         "url": "https://www.ea.com/games/apex-legends/news", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("apex", False, apex)
    records.extend(apex)

    # --- FORTNITE ---
    fn = [
        {"game_id": "fortnite", "layer": "controls", "title": "90s Building Sequence and Piece Control Grids",
         "body": "Execute 90s: Ramp -> Wall in front -> Wall to side -> Wall below -> Floor -> Ramp jump. Keep crosshairs centered on grid intersections to prevent accidental wall misplacements.",
         "url": "https://fortnite.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]},
        {"game_id": "fortnite", "layer": "controls", "title": "Right-Hand Edit Peeks and Mongraal Classic",
         "body": "Take opponent wall, edit top-left triangle or window, place cone inside opponent box, reset wall, then execute right-hand peanut-butter peek for zero-damage trades.",
         "url": "https://fortnite.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]},
        {"game_id": "fortnite", "layer": "tactics", "title": "Endgame Tarps and Layer Management",
         "body": "In moving storm circles, secure second-height or ultimate low ground. Tarp forward using Wood or Hard Mats (Metal) with floor-and-cone ceilings to block vertical laser fire.",
         "url": "https://fortnite.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]},
        {"game_id": "fortnite", "layer": "maps", "title": "High Ground Power Positions on Chapter Islands",
         "body": "Capture Weather Stations and forecast towers to reveal future storm circle locations before opponent squads begin rotating.",
         "url": "https://fortnite.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]},
        {"game_id": "fortnite", "layer": "glitch", "title": "Cone Phase Exploit for Box Breaches",
         "body": "Place a ramp or inverted cone behind your character, jump while pickaxing opponent wall; the ramp phases your model directly through the turbo-built wall.",
         "url": "https://fortnite.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]},
        {"game_id": "fortnite", "layer": "qa", "title": "Zero Build vs Battle Royale: What weapon priorities differ?",
         "body": "Zero Build demands high-accuracy scoped rifles, port-a-bunkers, and shockwave grenades for emergency positioning, whereas Battle Royale emphasizes shotgun burst damage and piece control.",
         "url": "https://fortnite.com", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]},
        {"game_id": "fortnite", "layer": "links", "title": "Fortnite Competitive FNCS Portal",
         "body": "Official FNCS tournament rules, scoring brackets, and competitive patch notes.",
         "url": "https://www.fortnite.com/competitive/news", "genre": "battle_royale", "platforms": ["pc", "ps5", "xbox", "switch", "android", "ios"]}
    ]
    check_isolation("fortnite", False, fn)
    records.extend(fn)

    # --- FREE-FIRE ---
    ff = [
        {"game_id": "free-fire", "layer": "controls", "title": "Drag-Headshot Touchscreen Sensitivity Calibration",
         "body": "When pressing the Fire button, flick thumb sharply upward in the direction of the enemy head. Set General Sensitivity to 95-100% and Red Dot to 90% for instant auto-lock headshots.",
         "url": "https://ff.garena.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "free-fire", "layer": "controls", "title": "Fast Gloo Wall Deployment Sequence",
         "body": "Configure Quick Gloo Wall button. Sequence: Fire -> Tap Gloo Wall -> Drag aim to ground -> Tap Crouch -> Deploy. This shields incoming sniper rounds in under 0.2 seconds.",
         "url": "https://ff.garena.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "free-fire", "layer": "tactics", "title": "Character Skill Combinations (Alok, Kelly, Hayato, Moco)",
         "body": "Combine Alok Drop the Beat (healing + movement speed) with Kelly Dash, Hayato Bushido (armor penetration upon taking damage), and Moco Hacker's Eye to track targets through walls.",
         "url": "https://ff.garena.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "free-fire", "layer": "maps", "title": "Bermuda Peak and Clock Tower Control Protocol",
         "body": "Peak houses offer 360-degree overwatch over central plains. Use Landmines behind doorway entrances and hold roof balconies with long-range marksman rifles.",
         "url": "https://ff.garena.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "free-fire", "layer": "qa", "title": "Which weapon class delivers fastest TTK in Clash Squad?",
         "body": "Shotguns like M1887 (Double Barrel) and SMGs like MP40 dominate close quarters with lethal 2-shot burst damage against level 3 vests.",
         "url": "https://ff.garena.com", "genre": "battle_royale", "platforms": ["ios", "android"]},
        {"game_id": "free-fire", "layer": "links", "title": "Garena Free Fire Official Portal",
         "body": "Official FFWS tournament rules, character balance updates, and weapon tier lists.",
         "url": "https://ff.garena.com/en", "genre": "battle_royale", "platforms": ["ios", "android"]}
    ]
    check_isolation("free-fire", False, ff)
    records.extend(ff)

    return records


# ==============================================================================
# 2. SPORTS REALM (5 GAMES)
# ==============================================================================
def get_sports_records() -> list[dict]:
    records = []

    # --- FC27 (Football) ---
    fc27 = [
        {"game_id": "fc27", "layer": "controls", "title": "Precision Timed Finishing and Trivela Shots",
         "body": "Activate Timed Finishing in controller settings. Tap Shoot once to charge power bar (2.5 - 3 bars), then tap Shoot a second time right as player foot makes contact with the ball for green-timing speed boost.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "controls", "title": "Controlled Sprint (R1/RB) and Ball Roll Chaining",
         "body": "Hold R1/RB while jogging with high-dribble agility players. Chain Right Stick sideways for 0.5s to ball-roll around outstretched center-back challenges before slipping through balls.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "tactics", "title": "4-2-3-1 Compact Mid-Block with Double CDM Cover",
         "body": "Set both defensive midfielders to 'Cut Passing Lanes' and 'Cover Center'. Fullbacks set to 'Stay Back While Attacking'. This shields against counter-attacks while letting CAM orchestrate attacks.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "tactics", "title": "Half-Space Overload and Cutback Execution",
         "body": "Advance down the flank, hold Controlled Sprint into the penalty box byline, and execute a driven cutback pass to an oncoming midfielder on the edge of the box.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "maps", "title": "Pitch Geometry: Channel Runs and Half-Spaces",
         "body": "Divide attacking third into 5 vertical lanes. In 4-3-3 systems, underlapping central midfielders occupy the half-spaces between opposing fullbacks and center-backs to create 3v2 box overloads.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "glitch", "title": "Driven German Cross Overload Routine",
         "body": "Trigger an L1 run on your central midfielder, hold the ball near midfield sideline, then perform an L1 + Cross lob toward the far post for an unmarkable running header over the opposing fullback.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "qa", "title": "What PlayStyles+ grant the highest meta advantage?",
         "body": "Anticipate+ on defenders guarantees clean standing tackles without fouls. Quick Step+ and Finesse Shot+ remain premier meta perks for wide attackers and central playmakers.",
         "url": "https://ea.com/games/ea-sports-fc", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "fc27", "layer": "links", "title": "EA SPORTS FC Official Pitch Notes",
         "body": "Official live tuning updates, gameplay patch notes, and esports championship guidelines.",
         "url": "https://www.ea.com/games/ea-sports-fc/pitch-notes", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]}
    ]
    records.extend(fc27)

    # --- EFOOTBALL (Football) ---
    efb = [
        {"game_id": "efootball", "layer": "controls", "title": "Stunning Pass and Stunning Shot Execution",
         "body": "Simultaneously press Right Trigger (Sprint) and Pass/Shot button to trigger the Stunning animation. While the wind-up is longer, Stunning Shots travel with 30% higher velocity and dip sharply.",
         "url": "https://konami.com/efootball", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "ios", "android"]},
        {"game_id": "efootball", "layer": "controls", "title": "Match-Up Defending and Shoulder Charge",
         "body": "Hold L2/LT (Match-up) to jockey and automatically intercept passing lanes. Double tap X/Square when side-by-side with ball carrier to execute a legal shoulder barge to dispossess.",
         "url": "https://konami.com/efootball", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "ios", "android"]},
        {"game_id": "efootball", "layer": "tactics", "title": "Quick Counter vs Possession Game Tactical Styles",
         "body": "Quick Counter provides aggressive forward runs immediately upon turnover with high defensive line. Pair with Anchor Man CDM to prevent central counters.",
         "url": "https://konami.com/efootball", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "ios", "android"]},
        {"game_id": "efootball", "layer": "qa", "title": "How to optimize Player Progression points for eFootball cards?",
         "body": "Prioritize Speed, Acceleration, and Tight Possession first. Defensive stats should be raised to thresholds of 85+ for Center Backs.",
         "url": "https://konami.com/efootball", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "ios", "android"]},
        {"game_id": "efootball", "layer": "links", "title": "eFootball Official Konami Portal",
         "body": "Official live updates, maintenance schedules, and Dream Team event calendars.",
         "url": "https://www.konami.com/efootball", "genre": "sports", "platforms": ["pc", "ps5", "xbox", "ios", "android"]}
    ]
    records.extend(efb)

    # --- FIFA (Football) ---
    fifa = [
        {"game_id": "fifa", "layer": "controls", "title": "Low Driven Shot and Skill Move Cancels",
         "body": "Charge shot power to 2.5 bars, then tap both bumpers (L1 + R1 / LB + RB) right before strike to drill the ball along the turf past diving goalkeepers.",
         "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "fifa", "layer": "tactics", "title": "4-4-2 Flat Balance and High Press Traps",
         "body": "Set team instructions to 'Press After Possession Loss' with 71 Depth. The 71 Depth setting automatically triggers offside traps when opponent plays backward passes.",
         "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "fifa", "layer": "qa", "title": "What camera angle offers the best tactical view of the entire pitch?",
         "body": "Tele Broadcast with Camera Height set to 17-20 and Camera Zoom set to 0-3 provides maximum vision of wide wing runs and defensive transitions.",
         "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "fifa", "layer": "links", "title": "FIFA Ultimate Team Official Database",
         "body": "Comprehensive player stats, squad builder tools, and historical price trackers.",
         "url": "https://www.ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]}
    ]
    records.extend(fifa)

    # --- NBA2K (Basketball - MUST NOT HAVE FOOTBALL MARKERS!) ---
    nba2k = [
        {"game_id": "nba2k", "layer": "controls", "title": "Pro Stick Rhythm Shooting Mechanics",
         "body": "Pull down Right Stick to start shot timing, then push up Right Stick matching the player release point at the top of the jump for green window boosts. Eliminates button timing latency.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "controls", "title": "Size-Up Escape and Crossover Input Chaining",
         "body": "Hold R2/RT and flick Right Stick diagonally down towards non-ball hand to trigger momentum size-up escapes. Immediately burst forward with Left Stick to blow past perimeter defenders.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "tactics", "title": "Horns Set and Pick-and-Roll Spacing",
         "body": "Position big men at both high elbows with shooters in both corners. Call screen from center. If drop coverage holds, take open pull-up jumper; if hedge defender steps up, bounce pass to diving roll-man.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "tactics", "title": "2-3 Zone Defense and Corner Rotation Pacing",
         "body": "Guards cover top of key and wings while big men protect paint and rotate to baseline corner threes on skipped passes. Forces opponents into contested low-percentage midrange jumpers.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "maps", "title": "Court Dimensions: Elbow, Dunker Spot, Corner 3s",
         "body": "Corner 3-pointers are 22 feet away compared to 23.75 feet at the top of the key. Always position spot-up shooters in the corners to create maximum floor spacing for rim attacks.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "glitch", "title": "Quick Stop Speed-Boost Animation Cancel",
         "body": "While sprinting horizontally across the three-point arc, tap L2/LT once to instantly kill forward momentum, allowing an immediate stationary green-window jumper before contest arrives.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "qa", "title": "What badges provide the highest green window increase for shooters?",
         "body": "Deadeye reduces contest penalty on closing defenders, while Limitless Range and Set Shot Specialist expand green windows from beyond 28 feet.",
         "url": "https://nba.2k.com", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]},
        {"game_id": "nba2k", "layer": "links", "title": "NBA 2K Official Gameplay Tuning Hub",
         "body": "Official patch notes, badge threshold requirements, and 2K League tournament data.",
         "url": "https://nba.2k.com/news", "genre": "sports_court", "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"]}
    ]
    check_isolation("nba2k", False, nba2k)
    records.extend(nba2k)

    # --- ROCKET LEAGUE (Car Soccer - MUST NOT HAVE FOOTBALL MARKERS!) ---
    rl = [
        {"game_id": "rocket-league", "layer": "controls", "title": "Half-Flip 180-Degree Directional Recovery",
         "body": "Execute backflip (Pull back + double jump), immediately cancel the flip by pushing Left Stick directly forward, then hold Directional Air Roll (Left or Right) to land wheels facing backward.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "controls", "title": "Fast Aerial and Double Jump Launch Technique",
         "body": "Hold jump and tilt car back 45 degrees, release jump while boosting, then tap jump second time while boosting to reach ceiling heights in half the time of standard single-jump aerials.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "tactics", "title": "3v3 Rotational Back-Post Positioning",
         "body": "When rotating defensively, enter goal via the back post (post furthest from the ball). This provides a 180-degree view of incoming shots and clears without awkward reverse saves.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "tactics", "title": "Boost Pad Management and Shadow Defense",
         "body": "Do not chase 100-boost corner orbs when under pressure. Path along small boost pad lanes (each pad grants 12 boost; 3 pads = 36 boost, enough for any aerial ceiling save). Match attacker speed.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "maps", "title": "Arena Geometry: Wall Curves and Backboard Clears",
         "body": "The transition curve between floor and wall creates awkward bounces. Challenge balls before they hit the curve or wait on the backboard to clear rebounds away from front-net danger.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "glitch", "title": "Flip Reset Underneath Ball Physics",
         "body": "Make contact with all 4 wheels simultaneously on the bottom surface of the airborne ball. The game engine treats this as landing on a flat surface, granting an infinite-duration second flip.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "qa", "title": "Octane vs Fennec: What are the differences?",
         "body": "Both cars share the identical Octane hitbox. The Fennec model matches the rectangular visual bounds of the hitbox more closely, making corner touches feel more visually intuitive for many pros.",
         "url": "https://rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]},
        {"game_id": "rocket-league", "layer": "links", "title": "Rocket League RLCS Esports Hub",
         "body": "Official tournament broadcasts, competitive rank distribution tables, and patch logs.",
         "url": "https://esports.rocketleague.com", "genre": "racing", "platforms": ["pc", "ps5", "xbox", "switch"]}
    ]
    check_isolation("rocket-league", False, rl)
    records.extend(rl)

    return records


# ==============================================================================
# 3. STRATEGY REALM (4 GAMES)
# ==============================================================================
def get_strategy_records() -> list[dict]:
    records = []

    # --- DOTA2 ---
    dota = [
        {"game_id": "dota2", "layer": "controls", "title": "Creep Aggro Pull and Animation Canceling",
         "body": "Issue an attack command (Right-click or A-click) on an enemy hero anywhere on the map while within 500 units of enemy lane creeps. The creeps immediately re-target onto your hero, pulling them to your high ground.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "controls", "title": "Quickcast and Directional Move Keybindings",
         "body": "Enable Quickcast on key spells (Blink Dagger, Hex, Eul's). Bind Directional Move to bypass pathfinding algorithms for precise Slark Pounces, Shadow Fiend Razes, and Force Staff angles.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "tactics", "title": "Smoke of Deceit and Roshan Timing Windows",
         "body": "Pop Smoke of Deceit on night cycles or immediately after enemy core shows on opposite side lane. Ward opponent jungle choke points, eliminate support pick-offs, and convert into Aegis of the Immortal.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "tactics", "title": "Lane Equilibrium and Neutral Camp Stacking",
         "body": "Stack neutral camps at :53-:55 second marks of every minute. Support pulling small neutral camp at :15/:45 seconds denies entire allied creep wave experience from opposing offlaner.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "maps", "title": "Tormentor and Outpost Map Vision Priorities",
         "body": "Capture Outposts before contesting Tormentors at the 20-minute mark. Vision over river runes at 6, 8, and 10 minutes dictates mid tempo and gank vulnerability.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "glitch", "title": "Manta Style Projectile Evasion Invulnerability",
         "body": "Activating Manta Style grants 0.1 seconds of invulnerability (disjoint window). Time activation the instant targeted projectile spells (Stun, Finger of Death) hit to disjoint damage entirely.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "qa", "title": "How does Buyback cooldown and gold penalty work?",
         "body": "Buyback costs scale with net worth and game time: 200 + (NetWorth / 13). Buyback incurs an 8-minute cooldown and adds 25 seconds to your next death timer. Never buyback without objective urgency.",
         "url": "https://dota2.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "dota2", "layer": "links", "title": "Dota 2 Official Patch Notes and Liquipedia",
         "body": "Valve official hero balance notes, item change logs, and The International brackets.",
         "url": "https://www.dota2.com/patches", "genre": "moba", "platforms": ["pc"]}
    ]
    check_isolation("dota2", False, dota)
    records.extend(dota)

    # --- LOL (League of Legends) ---
    lol = [
        {"game_id": "lol", "layer": "controls", "title": "Attack Move Click and Orb-Walking Technique",
         "body": "Bind Attack Move Click to Left Click or A key. Click ground to move, press Attack Move to target closest enemy unit within attack range, and click to move again as soon as projectile launches.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "controls", "title": "Flash Animation Buffering on Crowd Control Spells",
         "body": "Input spell first, then press Flash during the wind-up animation (e.g. Ahri Charm, Lee Sin Kick, Cassiopeia Ult). Spells fire from the post-Flash destination with zero opponent reaction window.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "tactics", "title": "Wave Freezing and Slow Push Crash Sequences",
         "body": "Keep 3-4 extra enemy ranged minions outside your turret attack perimeter to maintain an indefinite lane freeze. Build a 3-wave slow push before crashing into turret to execute dives with jungler.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "tactics", "title": "Dragon Soul and Baron Nashor Setup Routines",
         "body": "Clear vision around Baron pit 60 seconds prior to spawn using Control Wards and Sweeper lens. Force enemy face-checks through unwarded jungle corridors.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "maps", "title": "Summoner's Rift River Choke Points and Warding Hexes",
         "body": "Deep ward enemy blue/red buff intersections at 3:15 to track initial jungler gank pathing. Control river scuttle crabs to provide free movement speed for laner rotations.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "glitch", "title": "Wall Flash Thickness Navigation",
         "body": "Flash distance is 400 units, but if the cursor reaches more than 51% through thick terrain walls, the game engine automatically displaces your champion to the opposite side.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "qa", "title": "When should you prioritize Rift Herald vs Dragon?",
         "body": "Early Rift Herald secures local turret plating gold (worth 125g per plate) to accelerate carry item spikes, whereas early Dragons build toward permanent game-ending Dragon Soul buffs.",
         "url": "https://leagueoflegends.com", "genre": "moba", "platforms": ["pc"]},
        {"game_id": "lol", "layer": "links", "title": "League of Legends Official Patch Portal",
         "body": "Official Riot balance logs, champion rework updates, and LoL Esports schedule.",
         "url": "https://www.leagueoflegends.com/en-us/news/game-updates", "genre": "moba", "platforms": ["pc"]}
    ]
    check_isolation("lol", False, lol)
    records.extend(lol)

    # --- MLBB (Mobile Legends: Bang Bang) ---
    mlbb = [
        {"game_id": "mlbb", "layer": "controls", "title": "Hero Lock Mode and Advanced Targeting Setup",
         "body": "Enable Advanced Aim (separating Minion and Turret attack buttons) and Hero Lock mode. This prevents tapping nearby tanks or creeps during high-priority marksman or mage assassinations.",
         "url": "https://m.mobilelegends.com", "genre": "moba", "platforms": ["ios", "android"]},
        {"game_id": "mlbb", "layer": "controls", "title": "Flicker Combo Cancels (Chou, Franco, Tigreal)",
         "body": "Trigger CC ultimate, then immediately tap Flicker towards your teammates to drag caught opponents under friendly turrets before CC duration expires.",
         "url": "https://m.mobilelegends.com", "genre": "moba", "platforms": ["ios", "android"]},
        {"game_id": "mlbb", "layer": "tactics", "title": "Turtle Rotation and Retribution Spell Timing",
         "body": "Mid laner and Roamer must rotate to Turtle lane at 2:00 mark. Jungler holds Retribution until Turtle health bar aligns with the Retribution true damage indicator badge.",
         "url": "https://m.mobilelegends.com", "genre": "moba", "platforms": ["ios", "android"]},
        {"game_id": "mlbb", "layer": "maps", "title": "Land of Dawn Bush Camping and Lord Pushes",
         "body": "Enhanced Lord spawns at 12:00. Clear all three lanes before capturing Lord so enhanced minion waves crash simultaneously across all three lanes.",
         "url": "https://m.mobilelegends.com", "genre": "moba", "platforms": ["ios", "android"]},
        {"game_id": "mlbb", "layer": "qa", "title": "What emblem talents give junglers fastest camp clears?",
         "body": "Custom Assassin Emblem with Thrill (adaptive attack), Seasoned Hunter (monster damage), and War Cry (consecutive attack bonus) delivers peak clear speed.",
         "url": "https://m.mobilelegends.com", "genre": "moba", "platforms": ["ios", "android"]},
        {"game_id": "mlbb", "layer": "links", "title": "Mobile Legends Official Esports Hub",
         "body": "Official MPL championship schedules, hero tier rankings, and balance patches.",
         "url": "https://m.mobilelegends.com", "genre": "moba", "platforms": ["ios", "android"]}
    ]
    check_isolation("mlbb", False, mlbb)
    records.extend(mlbb)

    # --- STARCRAFT (StarCraft II) ---
    sc2 = [
        {"game_id": "starcraft", "layer": "controls", "title": "Camera Hotkeys and Control Group Setup",
         "body": "Assign base camera hotkeys (F1-F4) to mineral lines for instant worker injections and defense. Group main production facilities on Hotkey 4/5 and primary army on 1-3.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "controls", "title": "Rapid Fire Keybinding Configuration",
         "body": "Configure secondary keybinding for Target Choose in hotkeys file to duplicate skill hotkey (e.g. Creep Tumor C, Ravager Bile C, Snipe R). Hold key down to fire abilities instantly.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "tactics", "title": "Supply Deposition Pacing and Macro Mechanics",
         "body": "Never get supply blocked. Terran builds Supply Depot at 14 and continuous depoting; Protoss keeps Pylon chronoboost active; Zerg times Overlords per Queen injection cycle.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "tactics", "title": "Timing Attacks and Expansion Defenses",
         "body": "Hit opponent base precisely when key combat upgrade finishes (+1 Attack, Stimpack, Warp Gate). Expanding behind a timing attack guarantees economic advantage.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "maps", "title": "Ramp Choke Points and High-Ground Vision",
         "body": "Wall off natural ramps with Supply Depots and Barracks or Pylon and Gateways to block early Zergling or Reaper rushes. High ground gives 100% fog-of-war vision advantage.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "glitch", "title": "Worker Mineral Walk Pathing Clipper",
         "body": "Issuing a harvest command on a visible mineral patch causes workers to ignore unit collision entirely, allowing them to phase through enemy army blockades.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "qa", "title": "What is the optimal worker count per base?",
         "body": "Ideal saturation is 16 workers on minerals (2 per patch across 8 patches) plus 6 workers on geysers (3 per gas refinery), totaling 22 workers per base.",
         "url": "https://starcraft2.com", "genre": "strategy", "platforms": ["pc"]},
        {"game_id": "starcraft", "layer": "links", "title": "TeamLiquid SC2 Strategy and Match Hub",
         "body": "Comprehensive build orders, Liquipedia tournament archives, and pro replay databases.",
         "url": "https://tl.net", "genre": "strategy", "platforms": ["pc"]}
    ]
    check_isolation("starcraft", False, sc2)
    records.extend(sc2)

    return records


# ==============================================================================
# 4. STORY / RPG REALM (10 GAMES)
# ==============================================================================
def get_story_records() -> list[dict]:
    records = []

    # --- ELDEN RING ---
    er = [
        {"game_id": "elden-ring", "layer": "controls", "title": "Parry Timing Windows and Guard Counters",
         "body": "Parry small shields (Buckler) have the earliest active frames (frames 4-10). Press L2 as the enemy hand begins forward swinging. Guard Counters: Press R2 immediately after blocking an attack with a 100% physical shield.",
         "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "elden-ring", "layer": "tactics", "title": "Stance Break Poise Damage Multipliers",
         "body": "Heavy jump attacks, charged R2s, and specific Ashes of War (Lion's Claw, Cragblade) deal massive stance poise damage (30-40 poise). Triggering a stance break allows a critical riposte.",
         "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "elden-ring", "layer": "maps", "title": "Sacred Tear and Golden Seed Early Route",
         "body": "Sprint through Weeping Peninsula churches (Fourth Church, Church of Pilgrimage, Callu Baptismal Church) without fighting bosses to upgrade Flask healing potency to +4 within 20 minutes.",
         "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "elden-ring", "layer": "glitch", "title": "Zip Glitch and Physics Collision Clip",
         "body": "Guarding while micro-tapping forward on specific framerates creates an accumulator overflow, teleporting player character miles forward across map gaps.",
         "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "elden-ring", "layer": "qa", "title": "What Vigor threshold is mandatory for late-game DLC zones?",
         "body": "Soft caps for Vigor occur at 40 and 60. Leveling Vigor to 60 gives 1900 HP, which is necessary to survive combo hits from endgame and Shadow of the Erdtree bosses.",
         "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "elden-ring", "layer": "puzzle", "title": "Grand Lift of Dectus Medallion Halves",
         "body": "Reconstruct the Dectus Medallion by retrieving the Left half from the chest at Fort Haight (East Limgrave) and the Right half from Fort Faroth (Dragonbarrow, Caelid). Raise medallion at lift base to access Altus Plateau.",
         "chapter": "Limgrave and Caelid Fortresses", "keywords": ["dectus", "lift", "medallion", "haight", "faroth"],
         "steps_en": ["Travel to Fort Haight in East Limgrave and loot left half from tower chest", "Ride through Caelid to Fort Faroth and sprint past bats to roof chest for right half", "Stand on plinth at base of Grand Lift of Dectus and press interact to ascend"],
         "buttons_en": ["Interact: Triangle / Y / E"],
         "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "elden-ring", "layer": "links", "title": "Elden Ring Fextralife Wiki and Map",
         "body": "Comprehensive item locations, NPC questlines, and interactive game maps.",
         "url": "https://eldenring.wiki.fextralife.com", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("elden-ring", False, er)
    records.extend(er)

    # --- CYBERPUNK 2077 ---
    cp = [
        {"game_id": "cyberpunk", "layer": "controls", "title": "Air Dash and Double Jump Bunnyhop Chaining",
         "body": "Equip Reinforced Tendons cyberware and unlock Air Dash perk in Reflexes tree. Input: Jump -> Air Dash -> Jump right as feet touch ground. Maintains 80mph travel speed through Night City.",
         "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cyberpunk", "layer": "tactics", "title": "Sandevistan vs Netrunner Quickhack Synergies",
         "body": "Sandevistan (Apogee) slows time by 85% for crit katana/pistol builds. Netrunners pair Cyberware Malfunction with Short Circuit for massive burst stacks on bosses.",
         "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cyberpunk", "layer": "maps", "title": "Dogtown High-Tier Iconics and Air Drop Caches",
         "body": "In Dogtown, watch for red smoke flares indicating supply crate drops. Eliminate Barghest guards to loot Tier 5++ weapons and permanent stat shards.",
         "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cyberpunk", "layer": "glitch", "title": "Infinite Carry Capacity Disassembly Trick",
         "body": "Disassembling weapons into crafting components converts heavy inventory items into zero-weight crafting items, avoiding over-encumbrance while storing thousands of materials.",
         "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cyberpunk", "layer": "qa", "title": "How to unlock the secret Don't Fear the Reaper ending?",
         "body": "During Chippin' In conversation at Johnny's grave, select: 'The Guy who saved my life' -> 'Nah, fucked that up too' -> 'What do you want from me?' -> 'As far as second chances go, this is your last'. Wait 5 minutes on the roof choice.",
         "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cyberpunk", "layer": "puzzle", "title": "Breach Protocol Buffer Solving Algorithm",
         "body": "Align horizontal and vertical matrix rows to match target sequences (e.g. 55-BD-E9). Work backward from the final sequence target to find the starting entry point in the top row.",
         "chapter": "Night City Access Points", "keywords": ["breach", "protocol", "buffer", "matrix", "quickhack"],
         "steps_en": ["Examine target hex sequence requirements on right pane", "Identify intersection between top row and corresponding columns", "Click matching hex codes within buffer capacity limit to solve all 3 sequences"],
         "buttons_en": ["Select: Cross / A / Left Click"],
         "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "cyberpunk", "layer": "links", "title": "Cyberpunk 2077 Official Build Planner",
         "body": "Official perk trees, relic attribute simulators, and patch notes from CD PROJEKT RED.",
         "url": "https://www.cyberpunk.net/en/build-planner", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("cyberpunk", False, cp)
    records.extend(cp)

    # --- RED DEAD REDEMPTION 2 ---
    rdr2 = [
        {"game_id": "red-dead", "layer": "controls", "title": "Dead Eye Manual Tagging and Core Management",
         "body": "Reach Dead Eye Level 4 to manually paint target tags with R1/RB. Always consume Big Game Meat seasoned with Thyme, Mint, or Oregano to fortify Dead Eye, Health, and Stamina cores to gold.",
         "url": "https://rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "red-dead", "layer": "tactics", "title": "Clean Hunting Pelts and Weapon Requirements",
         "body": "Use Bow with Small Game Arrows for rodents/snakes; Varmint Rifle for rabbits/beavers; Bolt Action Rifle or Springfield with headshots for deer, wolves, and bears to preserve 3-star perfect pelts.",
         "url": "https://rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "red-dead", "layer": "maps", "title": "Legendary Animal Spawns and Trapper Outposts",
         "body": "Track clues (droppings, fur, blood) using Eagle Eye (L3 + R3) inside Legendary territories. Bring pristine pelts to the Trapper near Saint Denis or West Elizabeth to craft unique gear.",
         "url": "https://rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "red-dead", "layer": "glitch", "title": "Limpany Gold Bar Infinite Respawn Glitch",
         "body": "Inspect the sheriff office lockbox in burned town Limpany. Grabbing gold bar and saving during pickup animation causes bar to respawn on reload.",
         "url": "https://rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "red-dead", "layer": "qa", "title": "Where can you find the best free wild Arabian horse?",
         "body": "The White Arabian spawns on the western shore of Lake Isabella in the snowy Ambarino mountains. Approach slowly while calming with Square/X, mount, and break the horse.",
         "url": "https://rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "red-dead", "layer": "puzzle", "title": "Strange Statues Cave Riddle Solution",
         "body": "Inside the cave near Window Rock, count the fingers on each of the 7 statues. Press the buttons on statues with prime-number fingers (2, 3, 5, 7 fingers) to open the center plinth containing 3 gold bars ($1500).",
         "chapter": "Ambarino Window Rock Caverns", "keywords": ["statues", "fingers", "buttons", "cave", "gold"],
         "steps_en": ["Locate the hidden cave entrance north of Mysterious Hill house", "Inspect the seven statues and count fingers (one statue has an arm on the floor)", "Push buttons behind statues with 2, 3, 5, and 7 fingers only", "Collect 3 gold bars from opened central pedestal"],
         "buttons_en": ["Interact: Square / X / E"],
         "url": "https://rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "red-dead", "layer": "links", "title": "Red Dead Companion and Interactive Map",
         "body": "Official Rockstar companion app data, dinosaur bone coordinates, and rock carving locations.",
         "url": "https://www.rockstargames.com/reddeadredemption2", "genre": "story", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("red-dead", False, rdr2)
    records.extend(rdr2)

    # --- GTA V ---
    gtav = [
        {"game_id": "gta-v", "layer": "controls", "title": "Special Ability Usage (Franklin, Michael, Trevor)",
         "body": "Click L3 + R3 to activate character abilities: Franklin slows time while driving for sharp 100mph turns; Michael enters slow-motion bullet time; Trevor takes 50% reduced damage while dealing double.",
         "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "gta-v", "layer": "tactics", "title": "Stock Market Lester Assassination Mission Guide",
         "body": "Save Lester Assassination missions until after the Final Heist ($30M per character). Invest team funds into targeted stocks (Betta Pharmaceuticals, Debonaire, Fruit) before and after missions to reach $2.1B max cash.",
         "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "gta-v", "layer": "maps", "title": "Military Base Fort Zancudo Jet Infiltration",
         "body": "Approach Fort Zancudo from the northern mountain cliff in a fast sports car, leap over perimeter fence, sprint to open hangar, jump into P-996 Lazer jet, and fly low across ocean to evade homing missiles.",
         "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "gta-v", "layer": "glitch", "title": "Character Switch Wanted Level Reset",
         "body": "In Story Mode, when pursued by 5-star police, switch to an alternate character briefly, then switch back to clear police line of sight immediately.",
         "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "gta-v", "layer": "qa", "title": "Which crew members provide the best value on heists?",
         "body": "Select cheap crew members who gain stats without asking for higher cuts (e.g. Rickie Lukens hacker for 4%, Packie McReary gunman for 8%). Maximizes final payout.",
         "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "gta-v", "layer": "links", "title": "Grand Theft Auto V Official Guide",
         "body": "Rockstar Games official guide, Social Club leaderboards, and GTA Online patch logs.",
         "url": "https://www.rockstargames.com/gta-v", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("gta-v", False, gtav)
    records.extend(gtav)

    # --- GENSHIN IMPACT ---
    genshin = [
        {"game_id": "genshin", "layer": "controls", "title": "Elemental Burst I-Frame Dodging and Animation Cancels",
         "body": "Triggering Elemental Bursts (Q) gives complete invulnerability (i-frames) for 1-2 seconds, negating lethal boss attacks. Dash-canceling (Right Click / Shift) after normal attack combos resets attack strings.",
         "url": "https://genshin.hoyoverse.com", "genre": "rpg", "platforms": ["pc", "ps5", "ios", "android"]},
        {"game_id": "genshin", "layer": "tactics", "title": "Elemental Reactions: Vaporize, Melt, Hyperbloom",
         "body": "Apply Hydro and Dendro to produce Dendro Cores, then hit with Electro to trigger Hyperbloom (deals massive AoE damage scaling purely with Electro trigger's Elemental Mastery).",
         "url": "https://genshin.hoyoverse.com", "genre": "rpg", "platforms": ["pc", "ps5", "ios", "android"]},
        {"game_id": "genshin", "layer": "maps", "title": "Spiral Abyss Floor 12 Chamber Positioning",
         "body": "Group spread-out enemies using Anemo crowd control (Kazuha / Venti). Position yourself near room edges so ranged enemies naturally walk into your AoE burst fields.",
         "url": "https://genshin.hoyoverse.com", "genre": "rpg", "platforms": ["pc", "ps5", "ios", "android"]},
        {"game_id": "genshin", "layer": "qa", "title": "What is the pity system count for character banners?",
         "body": "Hard pity is at 90 wishes (soft pity begins at wish 74 with escalating 5-star rates). If the first 5-star is not the featured character, the next 5-star is 100% guaranteed featured.",
         "url": "https://genshin.hoyoverse.com", "genre": "rpg", "platforms": ["pc", "ps5", "ios", "android"]},
        {"game_id": "genshin", "layer": "puzzle", "title": "Inazuma Cube Relay Puzzle Alignment",
         "body": "Hit rotating mechanical cubes with normal attacks. Each hit rotates the targeted cube and adjacent linked cubes. Align all glowing petals on all cubes to face the same cardinal direction.",
         "chapter": "Inazuma Island Mechanisms", "keywords": ["cube", "relay", "inazuma", "petals", "mechanism"],
         "steps_en": ["Observe which cubes rotate together when struck", "Hit the outer unlinked cubes until their petal counts match", "Hit central master cube to sync all faces simultaneously"],
         "buttons_en": ["Attack: Left Click / Circle / B"],
         "url": "https://genshin.hoyoverse.com", "genre": "rpg", "platforms": ["pc", "ps5", "ios", "android"]},
        {"game_id": "genshin", "layer": "links", "title": "Genshin Impact Official Teyvat Interactive Map",
         "body": "Official Hoyoverse interactive map with chest locations, Oculus coordinates, and material respawns.",
         "url": "https://act.hoyolab.com/ys/app/interactive-map", "genre": "rpg", "platforms": ["pc", "ps5", "ios", "android"]}
    ]
    check_isolation("genshin", False, genshin)
    records.extend(genshin)

    # --- GOD OF WAR ---
    gow = [
        {"game_id": "god-of-war", "layer": "controls", "title": "Leviathan Axe Recall Stun and Combo Chaining",
         "body": "Throw Leviathan Axe with L2 + R2 to freeze distant enemies. Fight bare-handed with R1 combos to rapidly fill enemy Stun meters, then press Triangle to recall axe through the target for back damage.",
         "url": "https://playstation.com/games/god-of-war", "genre": "story", "platforms": ["pc", "ps5", "ps4"]},
        {"game_id": "god-of-war", "layer": "tactics", "title": "Valkyrie Sigrun Attack Counter Patterns",
         "body": "When Sigrun jumps into the air to blind the arena, turn Kratos around instantly using Quick Turn (Down on D-Pad). When she flies with staff aloft, throw axe immediately to stagger her out of the attack.",
         "url": "https://playstation.com/games/god-of-war", "genre": "story", "platforms": ["pc", "ps5", "ps4"]},
        {"game_id": "god-of-war", "layer": "maps", "title": "Niflheim Mist Realm Maze Farming Route",
         "body": "Move in a continuous clockwise circle through Ivaldi's Workshop. Open every chest in perimeter rooms before returning to center to accumulate Anchor of Fog items.",
         "url": "https://playstation.com/games/god-of-war", "genre": "story", "platforms": ["pc", "ps5", "ps4"]},
        {"game_id": "god-of-war", "layer": "puzzle", "title": "Nornir Rune Seal Chest Unlock Guide",
         "body": "Locate 3 rune seals matching symbols on locked Nornir chest. Ring spinning bells quickly before timer resets, or shatter hidden rune jars with axe throws to earn Idunn Apples and Blood Mead Horns.",
         "chapter": "Midgard Realm Exploration", "keywords": ["nornir", "chest", "runes", "bells", "idunn"],
         "steps_en": ["Find the golden Nornir chest and note its 3 rune letters (e.g. C, R, N)", "Locate the 3 corresponding rune stones in surrounding cliff faces or bell posts", "Hit or strike all three within the timed reset limit to open chest"],
         "buttons_en": ["Axe Throw: L2 + R1/R2", "Axe Recall: Triangle"],
         "url": "https://playstation.com/games/god-of-war", "genre": "story", "platforms": ["pc", "ps5", "ps4"]},
        {"game_id": "god-of-war", "layer": "qa", "title": "Which armor set offers highest cooldown and strength in endgame?",
         "body": "The Valkyrie Armor Set (looted from defeating Valkyries) provides elite stats across Strength, Defense, Runic, and massive Cooldown reduction for runic attacks.",
         "url": "https://playstation.com/games/god-of-war", "genre": "story", "platforms": ["pc", "ps5", "ps4"]},
        {"game_id": "god-of-war", "layer": "links", "title": "God of War Official PlayStation Guide",
         "body": "PlayStation official trophy guide, runic ability lists, and Valkyrie strategies.",
         "url": "https://www.playstation.com", "genre": "story", "platforms": ["pc", "ps5", "ps4"]}
    ]
    check_isolation("god-of-war", False, gow)
    records.extend(gow)

    # --- UNCHARTED 4 ---
    uc4 = [
        {"game_id": "uncharted-4", "layer": "controls", "title": "Grapple Hook Aerial Takedowns and Blind Fire",
         "body": "Press L1 at grapple anchor points to swing. While swinging over guards, press Square when crosshair highlights red to execute an instant aerial knockout. Use R2 without L2 for blind-fire from cover.",
         "url": "https://playstation.com/games/uncharted-4-a-thiefs-end", "genre": "story", "platforms": ["ps5", "ps4"]},
        {"game_id": "uncharted-4", "layer": "tactics", "title": "Crushing Difficulty Stealth Routes and Markings",
         "body": "On Crushing difficulty, enemies spot Nathan quickly. Hide in tall grass, tag guards using L2 + L3, and eliminate patrols on perimeter flanks before advancing.",
         "url": "https://playstation.com/games/uncharted-4-a-thiefs-end", "genre": "story", "platforms": ["ps5", "ps4"]},
        {"game_id": "uncharted-4", "layer": "puzzle", "title": "Cathedral Orion Constellation Beam Puzzle",
         "body": "In Chapter 8, rotate light dials behind church wall so light beams project onto corresponding star markings on wall to form the Orion constellation.",
         "chapter": "Chapter 8 - The Grave of Henry Avery", "keywords": ["crosses", "orion", "beams", "cathedral", "avery"],
         "steps_en": ["Examine front three crosses, then ask Sam to light rear lamp", "Manipulate light controls behind wall with analog sticks", "Aim Dismas, Jesus, and Getas beams at wall stars to complete Orion pattern"],
         "buttons_en": ["Interact: Triangle", "Rotate: Left/Right Stick"],
         "url": "https://playstation.com/games/uncharted-4-a-thiefs-end", "genre": "story", "platforms": ["ps5", "ps4"]},
        {"game_id": "uncharted-4", "layer": "puzzle", "title": "Founders Wheel Alignment Mechanism",
         "body": "In Chapter 11, line up geometric symbols on rotating pirate founder panels to match the pirate sketches in Nathan Drake's journal.",
         "chapter": "Chapter 11 - Hidden in Plain Sight", "keywords": ["founders", "wheel", "symbols", "journal", "clocktower"],
         "steps_en": ["Open Drake's journal (Touchpad) to view founder symbol sketches", "Rotate inner and outer dials so symbols align with journal lines", "Lock in each founder portrait in sequence"],
         "buttons_en": ["Journal: Touchpad", "Rotate: Left Stick"],
         "url": "https://playstation.com/games/uncharted-4-a-thiefs-end", "genre": "story", "platforms": ["ps5", "ps4"]},
        {"game_id": "uncharted-4", "layer": "qa", "title": "How many treasures and journal entries exist in Uncharted 4?",
         "body": "There are 109 collectible treasures, 25 journal entries, 23 journal notes, and 36 optional conversations across all chapters.",
         "url": "https://playstation.com/games/uncharted-4-a-thiefs-end", "genre": "story", "platforms": ["ps5", "ps4"]},
        {"game_id": "uncharted-4", "layer": "links", "title": "Uncharted 4 Official Naughty Dog Archive",
         "body": "Naughty Dog official production archives, patch history, and speedrun notes.",
         "url": "https://www.naughtydog.com", "genre": "story", "platforms": ["ps5", "ps4"]}
    ]
    check_isolation("uncharted-4", False, uc4)
    records.extend(uc4)

    # --- THE LAST OF US PART II ---
    tlou2 = [
        {"game_id": "the-last-of-us-2", "layer": "controls", "title": "Dodge Mechanics and Prone Grass Infiltration",
         "body": "Tap L1 right as an enemy melee strike swings to perform a flawless evade, opening a 2-second stagger window. Hold Circle to drop into full prone in tall grass to break enemy line of sight.",
         "url": "https://playstation.com/games/the-last-of-us-part-ii", "genre": "story", "platforms": ["ps5", "ps4", "pc"]},
        {"game_id": "the-last-of-us-2", "layer": "tactics", "title": "Clicker Stealth and Brick/Bottle Distractions",
         "body": "Clickers are blind but possess lethal echolocation. Crouch-walk at minimum stick tilt; throw bricks to cluster infected together, then eliminate with Molotov cocktails or shotgun blasts.",
         "url": "https://playstation.com/games/the-last-of-us-part-ii", "genre": "story", "platforms": ["ps5", "ps4", "pc"]},
        {"game_id": "the-last-of-us-2", "layer": "maps", "title": "Seattle Day 1 Downtown Exploration Hub",
         "body": "Use the map to visit the Courthouse, Bank of Downtown (looting Shotgun from vault), and Music Store to gather weapon parts and supplements early.",
         "url": "https://playstation.com/games/the-last-of-us-part-ii", "genre": "story", "platforms": ["ps5", "ps4", "pc"]},
        {"game_id": "the-last-of-us-2", "layer": "puzzle", "title": "Safe Combination Audio Clues and Notes",
         "body": "Safe combinations are hidden in nearby environmental notes, calendars, or audio tumblers. Listening closely to dial rotations reveals a louder click sound at the correct number.",
         "chapter": "Seattle Safes and Vaults", "keywords": ["safe", "combination", "code", "dial", "vault"],
         "steps_en": ["Locate environmental note with clue (e.g. wedding date or apartment number)", "Approach safe and turn tumbler dial", "Listen for distinct metallic click or input verified 3-digit combination"],
         "buttons_en": ["Interact: Triangle", "Turn Dial: D-Pad / Stick"],
         "url": "https://playstation.com/games/the-last-of-us-part-ii", "genre": "story", "platforms": ["ps5", "ps4", "pc"]},
        {"game_id": "the-last-of-us-2", "layer": "qa", "title": "What player upgrades should you unlock first on Grounded difficulty?",
         "body": "Prioritize Endure (survive lethal hits with 1 HP), Craft Silencers, and Listen Mode Movement Speed (when listen mode is available).",
         "url": "https://playstation.com/games/the-last-of-us-part-ii", "genre": "story", "platforms": ["ps5", "ps4", "pc"]},
        {"game_id": "the-last-of-us-2", "layer": "links", "title": "The Last of Us Part II Official Guide",
         "body": "Official Naughty Dog collectible trackers, Grounded mode walkthroughs, and accessibility settings.",
         "url": "https://www.naughtydog.com", "genre": "story", "platforms": ["ps5", "ps4", "pc"]}
    ]
    check_isolation("the-last-of-us-2", False, tlou2)
    records.extend(tlou2)

    # --- RESIDENT EVIL 4 ---
    re4 = [
        {"game_id": "resident-evil-4", "layer": "controls", "title": "Combat Knife Parry and Melee Kick Follow-Ups",
         "body": "Tap L1 the instant an enemy weapon swing or thrown axe approaches to perform a knife parry. Shooting enemy knees staggers them into prompt-based Roundhouse or Suplex kicks (Square/X).",
         "url": "https://residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "resident-evil-4", "layer": "tactics", "title": "Attache Case Inventory Space Management",
         "body": "Organize weapons, ammo boxes, and herbs horizontally/vertically. Combine Green + Red + Yellow herbs for maximum health boost and full healing. Sell completed treasures with matching gemstone colors.",
         "url": "https://residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "resident-evil-4", "layer": "maps", "title": "Village Center and Castle Catapult Navigation",
         "body": "In the opening Village fight, barricade the two-story house, push cabinet in front of window, grab W-870 Shotgun from upstairs wall, and survive until church bells toll.",
         "url": "https://residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "resident-evil-4", "layer": "puzzle", "title": "Church Stained Glass Dial Puzzle",
         "body": "Rotate the three colored stained glass dials (Red, Green, Blue) so colored shards fit seamlessly around the central Los Illuminados insignia without overlap.",
         "chapter": "Chapter 4 - The Church", "keywords": ["stained glass", "church", "dials", "colors", "insignia"],
         "steps_en": ["Pick up missing blue dial from church hallway shelf", "Insert dial into altar console alongside red and green dials", "Rotate each color dial until pattern locks into the central emblem"],
         "buttons_en": ["Rotate: Left Stick", "Switch Dial: D-Pad"],
         "url": "https://residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "resident-evil-4", "layer": "qa", "title": "How to defeat the Garrador without taking damage?",
         "body": "Garradors are blind and rely entirely on sound. Walk slowly, throw bells or shoot distant walls with silenced weapons to make noise, then shoot the exposed Plaga parasite on their back with a high-powered rifle.",
         "url": "https://residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "resident-evil-4", "layer": "links", "title": "Resident Evil 4 Official Capcom Guide",
         "body": "Official Capcom patch details, Professional S+ rank requirements, and merchant spinels guide.",
         "url": "https://www.residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("resident-evil-4", False, re4)
    records.extend(re4)

    # --- ASSASSIN'S CREED ---
    ac = [
        {"game_id": "assassins-creed", "layer": "controls", "title": "Parkour Up/Down Flow and Leap of Faith",
         "body": "Hold Parkour High Profile button (RT / R2) while moving toward ledges. Press Jump to ascend vertical grips or Drop to descend safely without fall damage. Synchronize at high viewpoints and Leap of Faith into haystacks.",
         "url": "https://ubisoft.com/game/assassins-creed", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "assassins-creed", "layer": "tactics", "title": "Social Stealth Blending and Whistle Lures",
         "body": "Blend with groups of monks or civilians in crowded plazas to bypass guarded gates. Crouch behind low walls and press Whistle to lure solitary guards into hidden blade assassinations.",
         "url": "https://ubisoft.com/game/assassins-creed", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "assassins-creed", "layer": "maps", "title": "Viewpoint Synchronization and Fast Travel Nodes",
         "body": "Climb high towers marked with eagle emblems to synchronize map sectors. This reveals all local side contracts, bureau locations, and fast-travel points across historical cities.",
         "url": "https://ubisoft.com/game/assassins-creed", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "assassins-creed", "layer": "puzzle", "title": "Isu Ancient Vault Door Mechanisms",
         "body": "Solve optical light beam alignments or astronomical stone wheels inside First Civilization Isu temples to unlock Pieces of Eden and precursor lore recordings.",
         "chapter": "Precursor Vaults and Crypts", "keywords": ["isu", "vault", "precursor", "light", "temple"],
         "steps_en": ["Locate energy light emitters in temple chamber", "Rotate mirrored pillars to redirect light beams toward receiver sockets", "Interact with unlocked central pedestal to collect ancient relics"],
         "buttons_en": ["Interact: Triangle / Y / E"],
         "url": "https://ubisoft.com/game/assassins-creed", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "assassins-creed", "layer": "qa", "title": "What tools are most effective for clearing fortress captains?",
         "body": "Smoke Bombs provide an instant 5-second cloud allowing 2-3 guaranteed assassinations, while Sleep Darts neutralize lookout snipers from range without triggering base alarms.",
         "url": "https://ubisoft.com/game/assassins-creed", "genre": "story", "platforms": ["pc", "ps5", "xbox"]},
        {"game_id": "assassins-creed", "layer": "links", "title": "Assassin's Creed Official Ubisoft Hub",
         "body": "Official franchise lore archives, patch notes, and Animus synchronization data.",
         "url": "https://www.ubisoft.com/en-us/game/assassins-creed", "genre": "story", "platforms": ["pc", "ps5", "xbox"]}
    ]
    check_isolation("assassins-creed", False, ac)
    records.extend(ac)

    return records


def main():
    shooters = get_shooter_records()
    sports = get_sports_records()
    strategy = get_strategy_records()
    story = get_story_records()

    all_packs = {
        "canonical_pack_shooters.json": shooters,
        "canonical_pack_sports.json": sports,
        "canonical_pack_strategy.json": strategy,
        "canonical_pack_story.json": story,
    }

    total_records = 0
    games_seen = set()
    layers_seen = set()

    for filename, pack in all_packs.items():
        out_path = INGEST_DIR / filename
        out_path.write_text(json.dumps(pack, indent=2, ensure_ascii=False), encoding="utf-8")
        total_records += len(pack)
        for r in pack:
            games_seen.add(r["game_id"])
            layers_seen.add(r["layer"])
        print(f"[OK] Wrote {len(pack):3d} records to {filename}")

    print(f"\n[SUMMARY]")
    print(f"Total packs written: {len(all_packs)}")
    print(f"Total records: {total_records}")
    print(f"Unique games covered: {len(games_seen)} / 30")
    print(f"Unique layers covered: {sorted(layers_seen)}")
    print(f"Games covered: {sorted(games_seen)}")


if __name__ == "__main__":
    main()
