#!/usr/bin/env python3
"""Canonical Mass Game Data & Button Action Generator for AIGAMERIA.

Generates comprehensive, multi-layer game datasets:
1. Multi-platform button mappings & trial/trainer actions (PS5, Xbox, PC, Mobile)
   across ALL catalog games (zero missing button data).
2. Deep gameplay layers (mechanics, tricks, maps, controls, tactics, Q&A, links)
   for famous titles and full catalog coverage.
3. Expanded catalog games: Overwatch 2, Rainbow Six Siege, Minecraft, Tekken 8, Street Fighter 6.
4. Strict football isolation verification.
5. Ingests via app.ingest_pipeline with SHA-256 raw archiving and SHA-1 deduplication.
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = REPO_ROOT / "backend-aigameria"
sys.path.insert(0, str(BACKEND_DIR))

from app import isolation

FOOTBALL_MARKER_RX = re.compile(
    r"\b(4-3-3|4-2-3-1|real madrid|mbapp[eé]|vinicius|bellingham|haaland|haland|"
    r"finesse|goalkeeper|fullback|winger|striker|penalty box|sbc|fut |ultimateteam)\b",
    re.I,
)

# New Top AAA Titles to add into catalog
NEW_CATALOG_GAMES = [
    {
        "kind": "game",
        "game_id": "overwatch-2",
        "name_en": "Overwatch 2",
        "name_fa": "اورواچ ۲",
        "realm": "shooter",
        "genre": "hero_shooter",
        "platforms": ["pc", "ps5", "xbox", "switch"],
        "rating_label_en": "Team Hero Synergy",
        "rating_value": 94,
        "stat_one_label_en": "Ultimate Tracking (ms)",
        "stat_one_value": 89,
        "stat_two_label_en": "Cooldown Cycling",
        "stat_two_value": 95,
        "accent_color": "#F97316",
        "aliases": ["ow2", "overwatch", "overwatch-2-hq"],
    },
    {
        "kind": "game",
        "game_id": "rainbow-six-siege",
        "name_en": "Rainbow Six Siege",
        "name_fa": "رینبو سیکس سیج",
        "realm": "shooter",
        "genre": "tactical_shooter",
        "platforms": ["pc", "ps5", "xbox"],
        "rating_label_en": "Breach & Recon Rating",
        "rating_value": 96,
        "stat_one_label_en": "Pixel Peek Accuracy",
        "stat_one_value": 97,
        "stat_two_label_en": "Destruction Geometry",
        "stat_two_value": 95,
        "accent_color": "#06B6D4",
        "aliases": ["r6", "siege", "rainbow6", "r6s"],
    },
    {
        "kind": "game",
        "game_id": "minecraft",
        "name_en": "Minecraft",
        "name_fa": "ماینکرفت",
        "realm": "story",
        "genre": "sandbox",
        "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"],
        "rating_label_en": "Spatial Architecture",
        "rating_value": 99,
        "stat_one_label_en": "Redstone Logic Speed",
        "stat_one_value": 98,
        "stat_two_label_en": "Survival Macro",
        "stat_two_value": 94,
        "accent_color": "#22C55E",
        "aliases": ["mc", "mine-craft"],
    },
    {
        "kind": "game",
        "game_id": "tekken-8",
        "name_en": "Tekken 8",
        "name_fa": "تکن ۸",
        "realm": "sports_court",
        "genre": "fighting",
        "platforms": ["pc", "ps5", "xbox"],
        "rating_label_en": "Frame Advantage Mastery",
        "rating_value": 97,
        "stat_one_label_en": "Heat Dash Execution (ms)",
        "stat_one_value": 96,
        "stat_two_label_en": "Just-Frame Input",
        "stat_two_value": 95,
        "accent_color": "#DC2626",
        "aliases": ["t8", "tekken"],
    },
    {
        "kind": "game",
        "game_id": "street-fighter-6",
        "name_en": "Street Fighter 6",
        "name_fa": "استریت فایتر ۶",
        "realm": "sports_court",
        "genre": "fighting",
        "platforms": ["pc", "ps5", "xbox"],
        "rating_label_en": "Drive System Dynamic",
        "rating_value": 95,
        "stat_one_label_en": "Drive Impact Reaction (ms)",
        "stat_one_value": 94,
        "stat_two_label_en": "Punish Counter Rate",
        "stat_two_value": 93,
        "accent_color": "#EAB308",
        "aliases": ["sf6", "street-fighter"],
    },
]

# Baseline & Granular Button Definitions per genre/platform
def build_button_actions() -> list[dict]:
    buttons: list[dict] = []

    # 1. Competitive PC Shooters (CS2, Valorant, Overwatch 2, Rainbow Six Siege)
    pc_shooters = [
        ("cs2", "pc", [
            ("mouse1", "Primary Fire", "شلیک اصلی", "Semi-auto or full-auto spray pattern", "Trainer measures recoil spray compensation and first 5-bullet grouping", "Pull mouse down along weapon spray curve", 90),
            ("mouse2", "Secondary Fire / Scope", "شلیک ثانویه / دوربین", "Toggle AWP/Scout zoom levels or deploy silencer/burst mode", "Trainer checks quick-zoom timing before snapshot firing", "Tap mouse2 once -> stabilize -> mouse1", 120),
            ("space", "Jump / Bunnyhop", "پرش / بانی‌هاپ", "Standard jump", "Trainer detects jump input within 16ms of landing tick for velocity maintenance", "Strafe left + mouse left -> jump on contact", 16),
            ("shift", "Silent Walk", "راه رفتن بی‌صدا", "Suppresses footstep audio radius completely", "Trainer measures audio circle reduction against radar distance", "Hold shift before entering peek angles", 0),
            ("ctrl", "Duck / Crouch Strafe", "نشستن / خم شدن", "Lowers player hitboxes and stabilizes first-shot accuracy", "Trainer verifies crouch-peek timing on mid-distance rifle duels", "Release A/D counter-strafe -> tap ctrl -> burst", 110),
            ("r", "Reload / Cancel", "تعویض خشاب / لغو", "Initiates magazine swap", "Trainer checks ammo conservation threshold; tests weapon quick-switch reload cancel", "Press Q twice after ammo count updates", 180),
            ("e", "Interact / Defuse", "تعامل / خنثی‌سازی بمب", "Defuses C4 or picks up ground utility/weapons", "Trainer measures fake defuse tap (0.1s) to bait peekers", "Tap E -> instant 180 snap to angle", 100),
            ("q", "Quick Switch", "سوئیچ سریع اسلحه", "Swaps to previously held weapon or knife", "Trainer evaluates AWP reset cadence between shots", "Shoot -> Q -> Q -> re-scope", 140),
            ("f", "Inspect Weapon", "بررسی اسلحه", "Weapon cosmetic inspect animation", "Trainer confirms zero combat penalty during inspect cadence", "Inspect cadence check", 0),
            ("1", "Primary Weapon", "اسلحه اصلی", "Equips primary rifle or sniper", "Direct weapon select slot", "Instant primary pull", 50),
            ("2", "Secondary Pistol", "اسلحه کمری", "Equips sidearm pistol", "Fast draw sidearm transition during rifle empty state", "Pistol swap transition", 60),
            ("3", "Knife / Melee", "چاقو / سلاح سرد", "Equips knife for maximum movement speed (250 units/s)", "Trainer confirms knife out during rotations for optimal rotation timing", "Knife draw sprint rotation", 40),
            ("4", "Grenade Cycle", "انتخاب نارنجک", "Cycles through smoke, flashbang, HE grenade, and molotov", "Trainer evaluates direct utility line-up setup speed", "Direct utility prime", 80),
        ]),
        ("valorant", "pc", [
            ("mouse1", "Primary Fire", "شلیک اصلی", "Rifle fire or shotgun burst", "Trainer measures 2-bullet burst accuracy and crosshair recoil recovery", "Two-tap burst -> counter-strafe reset", 95),
            ("mouse2", "Alt Fire / ADS Scope", "شلیک متناوب / هدف‌گیری", "ADS zoom or secondary shotgun burst", "Trainer measures zoom ADS delay vs hip-fire accuracy threshold", "Quick zoom peek", 110),
            ("space", "Jump", "پرش", "Standard jump and rope detach", "Trainer evaluates silent ledge drops and air-strafe trajectories", "Air strafe around corner", 80),
            ("shift", "Walk (Silent)", "راه رفتن بی‌صدا", "Completely eliminates walking footstep sounds", "Trainer tests audio perimeter awareness while clearing corners", "Hold shift when entering site choke", 0),
            ("ctrl", "Crouch", "نشستن", "Reduces spread and drops head hitbox", "Trainer checks anti-headshot crouch timing during rifle commitments", "Tap ctrl during bullet 3 of spray", 120),
            ("e", "Signature Ability", "قابلیت امضا", "Casts agent core signature skill (e.g. Dash, Heal, Smoke)", "Trainer evaluates ability pre-aim coordinate placement", "Cast ability -> instant weapon draw", 130),
            ("q", "Purchased Ability 1", "قابلیت ۱", "Deploys primary utility or flash", "Trainer measures flash pop timing before corner swing", "Deploy flash -> swing on pop", 150),
            ("c", "Purchased Ability 2", "قابلیت ۲", "Deploys trap, wall, or secondary utility", "Trainer verifies site lockdown anchor placement", "Pre-round anchor setup", 200),
            ("x", "Ultimate Ability", "قابلیت التیمیت", "Activates game-changing ultimate", "Trainer checks round economy impact and site execution timing", "Coordinate with team execute", 250),
            ("r", "Reload", "تعویض خشاب", "Reloads active firearm", "Trainer verifies cover security before reload commitment", "Step into cover -> reload", 180),
        ]),
        ("overwatch-2", "pc", [
            ("mouse1", "Primary Fire", "شلیک اصلی", "Fires hero primary weapon or projectile stream", "Trainer measures tracking smoothness and projectile lead prediction", "Crosshair tracking compensation", 85),
            ("mouse2", "Secondary Fire / Alt Mode", "شلیک ثانویه", "Fires alternate weapon mode, charge shot, or barrier", "Trainer evaluates charge release timing for maximum burst damage", "Charge up -> snap release", 120),
            ("shift", "Movement Ability / Cooldown 1", "قابلیت حرکتی ۱", "Dashes, teleports, grapples, or activates speed boost", "Trainer tracks escape path geometry and engagement reset", "Engage -> burst -> shift escape", 100),
            ("e", "Tactical Ability / Cooldown 2", "قابلیت تاکتیکی ۲", "Deploys hero utility, projectile deflect, grenade, or heal", "Trainer measures cooldown efficiency and enemy ability interception", "Deflect incoming ultimate burst", 140),
            ("q", "Ultimate Ability", "قابلیت التیمیت", "Triggers game-altering team fight ultimate", "Trainer tracks ultimate charge economy and combo synergy with teammates", "Track enemy defensive cooldowns before Q", 250),
            ("space", "Jump / Glide / Wall Climb", "پرش / گلاید", "Jumps or initiates vertical hero passives", "Trainer verifies vertical pathing and high-ground retake paths", "Wall climb -> drop attack", 90),
            ("v", "Quick Melee", "ضربه مشت سریع", "Delivers 30-40 damage instant melee strike", "Trainer tests animation canceling last shot into quick melee finisher", "Shoot -> V instant cancel", 60),
            ("r", "Reload", "تعویض خشاب", "Reloads weapon battery or clip", "Trainer monitors reload safety window behind tank shields", "Reload behind cover", 160),
        ]),
        ("rainbow-six-siege", "pc", [
            ("mouse1", "Primary Fire", "شلیک اصلی", "Fires weapon in semi, burst, or full-auto", "Trainer measures first-shot recoil kick compensation on 1x/2.5x optics", "Snap to head height -> burst", 80),
            ("mouse2", "Aim Down Sights (ADS)", "هدف‌گیری دقیق", "Raises weapon optic for pinpoint precision", "Trainer tests quick-ADS transition while leaning around barricades", "Lean -> ADS -> peek", 110),
            ("q", "Lean Left", "خم شدن به چپ", "Tilts operator torso and head left around cover", "Trainer detects quick-lean peek timing (Q-E jiggle) without exposing torso", "Q peek -> fire -> un-lean", 90),
            ("e", "Lean Right", "خم شدن به راست", "Tilts operator torso and head right around cover", "Trainer evaluates right-hand peek advantage geometry", "E peek -> pre-fire -> reset", 90),
            ("c", "Crouch", "نشستن", "Toggles crouch stance for low angle clearing", "Trainer tests crouch-walking audio discipline on reinforced floors", "Slow crouch clearance", 130),
            ("space", "Vault / Rappel", "پرش از مانع / طناب‌نوردی", "Vaults window frames, deployable shields, or scales exterior walls", "Trainer checks inverted rappel entry angles", "Rappel swing breach", 150),
            ("g", "Secondary Gadget", "گجت ثانویه", "Deploys frag grenade, flash, smoke, or breach charge", "Trainer checks grenade cook timing (3s) before room clearance", "Cook grenade -> toss through drone hole", 180),
            ("middle_mouse", "Unique Operator Gadget", "گجت اختصاصی", "Activates hard breach, EMP, stim pistol, or gadget scanner", "Trainer evaluates gadget placement on soft vs reinforced walls", "Deploy hard breach on reinforcement", 200),
            ("5", "Observation Drone / Cameras", "دوربین / درون", "Enters drone control or camera feed", "Trainer measures drone info gathering speed before operator push", "Drone check -> exit -> push", 120),
        ]),
    ]

    for gid, plat, action_list in pc_shooters:
        for bid, l_en, l_fa, norm_en, trial_en, combo_en, t_ms in action_list:
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": plat,
                "button_id": bid,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })

    # 2. Battle Royale & Multiplatform Shooters (Apex, Fortnite, Warzone, COD, PUBG) - PS5 & Xbox
    br_shooters = [
        ("apex", [
            ("r2", "ps5", "Fire / Shoot", "شلیک", "Fires equipped weapon", "Trainer tracks recoil smoothing during high-velocity strafing", "Strafe left/right while pulling trigger to eliminate recoil", 80),
            ("l2", "ps5", "Aim Down Sights (ADS)", "هدف‌گیری", "Stabilizes optic zoom and tightens projectile spread", "Trainer monitors ADS in-and-out quick scoping for shotgun peeks", "Slide -> ADS -> shoot -> release ADS", 95),
            ("cross", "ps5", "Jump / Superglide", "پرش / سوپرگلاید", "Jumps or climbs terrain", "Trainer measures 1-frame jump+crouch window at mantle apex for 400u/s superglide", "Mantle edge -> jump+crouch at peak (16ms)", 16),
            ("circle", "ps5", "Crouch / Slide", "نشستن / اسلاید", "Initiates slide when moving, or enters crouch", "Trainer checks slide cooldown recovery (2.5s) and fatigue bounce chaining", "Sprint 3 steps -> hold circle -> jump", 100),
            ("square", "ps5", "Reload / Interact / Open Door", "تعویض خشاب / باز کردن در", "Reloads gun or interacts with doors and loot crates", "Trainer checks door-blocking heal interaction mechanics", "Block door with body -> hold square to shield swap", 150),
            ("triangle", "ps5", "Holster / Weapon Swap", "غلاف کردن / تعویض اسلحه", "Taps to swap guns, holds to holster for maximum sprint velocity (299 u/s)", "Trainer evaluates holster frequency during repositioning", "Hold triangle immediately upon leaving combat", 70),
            ("l1", "ps5", "Tactical Ability", "قابلیت تاکتیکی", "Deploys legend tactical (e.g. Phase, Grapple, Smoke, Stim)", "Trainer calculates tactical launch angle and velocity trajectory", "Aim 45 deg -> tap L1 -> air strafe", 120),
            ("r1", "ps5", "Ping / Callout", "پینگ / علامت‌گذاری", "Highlights enemy positions, loot, or rotation routes", "Trainer evaluates ping accuracy and distance telemetry", "Double tap R1 for enemy contact alert", 50),
            ("l1_r1", "ps5", "Ultimate Ability", "قابلیت التیمیت", "Triggers legend ultimate ability", "Trainer monitors ultimate cooldown pacing and zone rotation placement", "Deploy ultimate to secure ring high ground", 200),
            ("r3", "ps5", "Melee Strike", "ضربه تن به تن", "Deals 30 damage with physical melee strike", "Trainer tests melee lunge tracking and door kick breaches", "Double tap melee to kick door open", 110),
        ]),
        ("fortnite", [
            ("r2", "ps5", "Attack / Place Build Piece", "حمله / ساخت دیوار", "Fires weapon or places targeted building piece (Wall)", "Trainer measures turbo-build placement response time (0.05s)", "Select wall -> hold R2 -> spin 360", 50),
            ("l2", "ps5", "Target / Place Stairs", "هدف‌گیری / ساخت پله", "Aims weapon or builds wooden/brick/metal ramp", "Trainer evaluates ramp rush piece order (Ramp + Floor + Wall)", "Place ramp -> look down -> floor -> wall", 80),
            ("r1", "ps5", "Next Weapon / Place Floor", "اسلحه بعدی / ساخت سقف", "Cycles inventory right or places horizontal floor tile", "Trainer tests double-edit floor + cone sequencing", "Floor R1 -> Cone L1 -> double edit", 60),
            ("l1", "ps5", "Prev Weapon / Place Roof (Cone)", "اسلحه قبلی / ساخت هرم", "Cycles inventory left or places pyramidal roof cone", "Trainer evaluates cone piece-control traps over enemy ramps", "Place cone over opponent to block high ground", 70),
            ("circle", "ps5", "Switch Mode / Edit", "حالت ساخت / ادیت", "Enters building blueprint mode or edits placed piece", "Trainer measures single-tile and double-tile edit confirmation latency", "Hold circle -> select tiles -> release to confirm", 75),
            ("cross", "ps5", "Jump", "پرش", "Jumps or deploys glider from launchpads", "Trainer evaluates jump fatigue reset timing and side-jump landing", "Sprint -> side jump around wall -> catch on floor", 90),
            ("square", "ps5", "Reload / Trap / Interact", "تعویض خشاب / تله", "Reloads weapon, loots chests, or places defensive trap", "Trainer monitors reload safety inside fully boxed cover", "Box in -> reload all weapons", 140),
            ("l3", "ps5", "Sprint / Tactical Sprint", "دویدن سرعتی", "Initiates maximum speed sprint with weapon lowered", "Trainer monitors stamina bar conservation during zone rotation", "Tac-sprint -> slide -> jump conservation", 110),
        ]),
        ("warzone", [
            ("r2", "ps5", "Fire Weapon", "شلیک اسلحه", "Fires primary gun", "Trainer measures trigger deadzone and burst pacing for long-range AR beams", "Pull trigger smoothly -> track moving target", 80),
            ("l2", "ps5", "Aim Down Sights (ADS)", "هدف‌گیری", "Enters weapon optic", "Trainer verifies center-screen pre-aim before ADS lock", "Align center dot -> ADS snap", 90),
            ("circle", "ps5", "Slide Cancel / Crouch", "اسلاید کنسل / نشستن", "Initiates slide and cancels momentum for instant sprint recovery", "Trainer measures slide-cancel button interval (Slide -> Slide -> Jump in 220ms)", "Circle -> Circle -> Cross for instant camera reset", 110),
            ("cross", "ps5", "Jump / Parachute", "پرش / چتر نجات", "Jumps, climbs obstacles, or opens parachute in mid-air", "Trainer measures low-altitude parachute cut timing for fast rooftop landings", "Cut chute -> drop 10m -> open chute before impact", 70),
            ("triangle", "ps5", "Armor Plate / Swap Weapon", "صفحه زره / تعویض اسلحه", "Hold to insert 3 armor plates; tap to switch weapons", "Trainer evaluates plating movement speed and tactical positioning", "Hold triangle while tactical-sprinting through doorway", 130),
            ("square", "ps5", "Reload / Loot / Open Door", "تعویض خشاب / لوت", "Reloads firearm or interacts with loadout drops and buy stations", "Trainer tests tap-to-interact looting speed on buy station buys", "Tap square -> instant buy UAV -> escape", 95),
            ("l1", "ps5", "Tactical Equipment", "تجهیزات تاکتیکی", "Throws flash, stun grenade, or injects stim for sprint reset", "Trainer evaluates stim boost timing during gas rotations", "Inject stim -> tac-sprint through gas zone", 120),
            ("r1", "ps5", "Lethal Equipment", "تجهیزات مرگبار", "Throws thermite, throwing knife, or Semtex", "Trainer measures throwing knife trajectory for instant downed enemy thirst", "Down enemy -> instant knife throw to thirst", 85),
        ]),
        ("cod", [
            ("r2", "ps5", "Fire Weapon", "شلیک اسلحه", "Standard firing mechanism", "Trainer evaluates first 3-shot precision accuracy", "Trigger pull with recoil counter", 80),
            ("l2", "ps5", "Aim Down Sights", "هدف‌گیری", "Precision weapon zoom", "Trainer tracks snap-to-target acquisition from sprint", "Snap ADS from sprint", 90),
            ("circle", "ps5", "Drop Shot / Crouch", "دروپ شات / نشستن", "Goes prone during gunfights to disrupt opponent headshot line", "Trainer measures prone transition latency while maintaining fire", "Shoot R2 + hold Circle simultaneously", 100),
            ("cross", "ps5", "Jump Shot", "جامپ شات", "Jumps laterally across corners to challenge held angles", "Trainer evaluates jump-shot peek velocity and camera advantage", "Sprint -> jump around corner -> ADS mid-air", 85),
            ("square", "ps5", "Reload", "تعویض خشاب", "Reloads magazine", "Trainer checks tactical reload cadence", "Reload behind hardcover", 140),
            ("triangle", "ps5", "Weapon Swap", "تعویض اسلحه", "Swaps between primary and secondary", "Trainer evaluates quick-draw pistol transition speed", "Primary dry -> tap triangle -> pistol finish", 70),
        ]),
        ("pubg", [
            ("r2", "ps5", "Shoot", "شلیک", "Fires weapon with authentic physical recoil simulation", "Trainer measures vertical recoil drag compensation per millisecond", "Pull right stick down continuously while firing", 90),
            ("l2", "ps5", "Aim / Shoulder Aim", "هدف‌گیری دقیق", "Soft aim on hold, full ADS on tap", "Trainer tests tap vs hold ADS transition calibration", "Tap L2 for instant scope view", 110),
            ("l3", "ps5", "Lean Left (ADS)", "خم شدن به چپ", "Tilts upper body left while aiming", "Trainer monitors head exposure percentage behind rock/tree cover", "Lean left -> 3-shot burst -> return to center", 100),
            ("r3", "ps5", "Lean Right (ADS)", "خم شدن به راست", "Tilts upper body right while aiming", "Trainer checks right-peek angle advantage", "Lean right -> scope shot -> reset", 100),
            ("circle", "ps5", "Crouch / Prone", "نشستن / دراز کشیدن", "Tap for crouch, hold for prone in tall grass", "Trainer evaluates grass silhouette concealment against sniper vantage", "Hold circle for prone sniper stance", 130),
            ("cross", "ps5", "Jump / Vault", "پرش / بالا رفتن از مانع", "Jumps or climbs compound walls", "Trainer tests ledge-grab roof climbing sequences", "Jump towards window -> press cross to vault", 120),
        ]),
    ]

    for gid, action_list in br_shooters:
        for bid, plat, l_en, l_fa, norm_en, trial_en, combo_en, t_ms in action_list:
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": plat,
                "button_id": bid,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })
            # Also add mirrored Xbox mapping
            xbox_id = {"r2": "rt", "l2": "lt", "r1": "rb", "l1": "lb", "cross": "a", "circle": "b", "square": "x", "triangle": "y", "l3": "ls", "r3": "rs"}.get(bid, bid)
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": "xbox",
                "button_id": xbox_id,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })

    # 3. Mobile Shooters & MOBA (COD Mobile, WZ Mobile, PUBG Mobile, Free Fire, MLBB)
    mobile_games = [
        ("cod-mobile", [
            ("virtual_joystick", "mobile", "Movement Joystick", "استیک حرکتی مجازی", "Controls 360 degree player movement on touch glass", "Trainer detects joystick deadzone and sprint lock boundary", "Drag joystick past outer threshold for auto-sprint", 50),
            ("tap_fire", "mobile", "Right Fire Button", "دکمه شلیک راست", "Fires weapon while allowing right thumb aim adjustment", "Trainer evaluates touch aim tracking while holding fire button", "Press and swipe down to control recoil pattern", 80),
            ("ads_button", "mobile", "One-Tap ADS / Scope", "دکمه زوم هدف‌گیری", "Opens weapon scope instantly or fires upon ADS completion", "Trainer checks quick-scope transition latency on sniper rifles", "Tap ADS -> align crosshair -> release to fire", 110),
            ("crouch_button", "mobile", "Slide / Crouch Button", "دکمه اسلاید و نشستن", "Initiates high-speed slide when pressed while moving", "Trainer measures slide-to-jump touch sequence latency", "Tap slide -> tap jump within 150ms for momentum hop", 120),
            ("jump_button", "mobile", "Jump Button", "دکمه پرش", "Jumps or climbs over low cover", "Trainer tests jump peek elevation around choke points", "Jump while sliding past doorway", 90),
            ("reload_button", "mobile", "Reload Button", "دکمه تعویض خشاب", "Reloads current weapon clip", "Trainer monitors reload initiation during tactical retreats", "Swipe to cover -> tap reload", 140),
            ("gyroscope", "mobile", "Gyroscope Sensor Aim", "سنسور ژیروسکوپ", "Uses physical device tilt for micro-aim adjustments", "Trainer measures degrees/second angular tilt precision on long range targets", "Tilt device gently downward during burst fire", 20),
        ]),
        ("wz-mobile", [
            ("virtual_joystick", "mobile", "Tactical Sprint Stick", "استیک حرکت تاکتیکال", "360-degree tactical sprint movement", "Trainer evaluates tac-sprint double push cadence", "Double push forward for tactical sprint", 50),
            ("tap_fire", "mobile", "Manual Fire", "شلیک دستی", "Triggers firearm burst", "Trainer measures touch screen firing stability", "Tap fire burst on mid-range targets", 80),
            ("ads_button", "mobile", "ADS Optic", "دوربین اسلحه", "Engages weapon optic", "Trainer verifies center-point alignment before touch", "Pre-aim target -> press ADS", 95),
            ("plate_button", "mobile", "Armor Plate Touch", "دکمه جایگذاری زره", "Inserts body armor plates", "Trainer checks tactical plate replenishment timing", "Hold armor icon while navigating cover", 130),
            ("crouch_button", "mobile", "Slide Cancel Touch", "اسلاید کنسل لمسی", "Initiates slide and cancels for speed boost", "Trainer tracks touch screen slide cancel cadence", "Slide icon -> jump icon in 200ms", 110),
        ]),
        ("pubg-mobile", [
            ("virtual_joystick", "mobile", "Sprint Joystick", "استیک دویدن", "Player locomotive control", "Trainer checks sprint lock engagement speed", "Swipe forward into lock zone", 50),
            ("tap_fire", "mobile", "Left Fire Button", "دکمه شلیک چپ", "Dedicated claw index finger fire button", "Trainer measures 4-finger claw grip stability during spray", "Hold left fire with index finger; aim with right thumb", 70),
            ("peek_left", "mobile", "Lean Left Button", "خم شدن به چپ", "Leans operator left from behind trees or rocks", "Trainer monitors head-only exposure duration during sniper peeks", "Tap lean left -> fire -> tap again to unpeek", 100),
            ("peek_right", "mobile", "Lean Right Button", "خم شدن به راست", "Leans operator right from cover", "Trainer evaluates lean-fire reaction time", "Tap lean right -> instant ADS burst", 100),
            ("scope_button", "mobile", "Scope Toggle", "باز کردن دوربین", "Opens 3x/4x/6x optic", "Trainer checks scope adjust slider calibration", "Tap scope -> adjust 6x down to 3x for spray", 120),
        ]),
        ("free-fire", [
            ("virtual_joystick", "mobile", "Movement Pad", "پد حرکتی", "Controls character movement and sprint", "Trainer tests quick rotation transitions", "Drag pad for instant 180 retreat", 60),
            ("tap_fire", "mobile", "One-Tap Headshot Drag", "دکمه شلیک هدشات", "Fires weapon with auto-aim drag feature", "Trainer measures upward thumb swipe velocity for one-tap headshots", "Swipe fire button rapidly upward toward enemy head", 75),
            ("gloo_wall", "mobile", "Gloo Wall Button", "دکمه گلو وال", "Instantly drops protective ice barrier in front of player", "Trainer evaluates Gloo Wall reaction speed when taking unexpected fire (<180ms)", "Take hit -> instant Gloo Wall tap -> crouch", 80),
            ("crouch_button", "mobile", "Crouch Shot", "نشستن", "Lowers player stance", "Trainer evaluates crouch-headshot combo timing", "Crouch -> drag shot -> stand up", 95),
        ]),
        ("mlbb", [
            ("virtual_joystick", "mobile", "Movement Wheel", "فرمان حرکتی", "Controls hero position and pathing across lanes", "Trainer measures stutter-step kiting movement between auto-attacks", "Move -> attack -> move immediately to cancel backswing", 60),
            ("basic_attack", "mobile", "Basic Attack / Target Lock", "حمله معمولی / قفل هدف", "Fires primary attack with minion/turret targeting options", "Trainer evaluates priority target lock on enemy carry/mage", "Tap hero icon to lock primary carry", 80),
            ("skill_1", "mobile", "Skill 1 (Primary Spell)", "مهارت ۱", "Casts primary ability with directional drag aim", "Trainer calculates skillshot trajectory lead prediction", "Drag skill indicator ahead of enemy movement vector", 110),
            ("skill_2", "mobile", "Skill 2 (Mobility/CC)", "مهارت ۲", "Casts crowd control or escape ability", "Trainer tests reaction flash/escape timing against ganks", "Cast dash over jungle terrain wall", 120),
            ("ultimate", "mobile", "Ultimate Skill", "مهارت التیمیت", "Unleashes hero signature teamfight ultimate", "Trainer tracks ultimate combo synergy and cooldown management", "Wait for tank CC -> unleash ultimate burst", 180),
            ("battle_spell", "mobile", "Battle Spell (Flicker/Retribution)", "اسپل نبرد", "Flicker teleport or Retribution jungle smite", "Trainer measures Retribution smite timing on Lord/Turtle HP thresholds", "Smite Lord at exact remaining HP threshold", 50),
        ]),
    ]

    for gid, action_list in mobile_games:
        for bid, plat, l_en, l_fa, norm_en, trial_en, combo_en, t_ms in action_list:
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": plat,
                "button_id": bid,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })

    # 4. Strategy & MOBA (Dota 2, LoL, StarCraft II) - PC
    strategy_games = [
        ("dota2", [
            ("q", "pc", "Ability 1 / Spell Q", "اسپل ۱", "Casts hero first ability", "Trainer evaluates cast range boundary and target acquisition speed", "Cast Q -> target hero -> queue next command", 120),
            ("w", "pc", "Ability 2 / Spell W", "اسپل ۲", "Casts hero second ability", "Trainer tracks crowd control chaining duration with teammates", "Chain stun immediately as previous CC ends", 130),
            ("e", "pc", "Ability 3 / Passive/Active", "اسپل ۳", "Casts third skill or activates passive steroid", "Trainer checks uptime efficiency during engagements", "Activate before committing to trade", 100),
            ("r", "pc", "Ultimate Ability", "مهارت التیمیت", "Unleashes ultimate team-fight spell", "Trainer monitors cooldown alignment and BKB (Black King Bar) piercing", "Wait out enemy spell immunity -> cast R", 220),
            ("space", "pc", "Select Hero / Center", "انتخاب هیرو / دوربین مرکزی", "Centers camera view directly over hero", "Trainer evaluates map-awareness camera panning vs snap-back hero center", "Pan across map -> tap space twice to recenter", 50),
            ("a", "pc", "Attack Move / Deny", "حمله به موقعیت / دینای کریپ", "Attack moves to point or denies allied creep below 50% HP", "Trainer measures last-hit and deny damage thresholds (±15 HP)", "Time attack animation to hit exactly as allied creep enters deny range", 85),
            ("s", "pc", "Stop / Cancel Animation", "توقف / لغو انیمیشن", "Instantly halts current action or cancels spell wind-up", "Trainer evaluates fake-cast animation baiting (cancel spell before cast point)", "Begin cast -> tap S to bait enemy BKB or blink", 70),
            ("tab", "pc", "Cycle Controlled Units", "جابجایی بین یونیت‌ها", "Cycles selection through summoned units, illusions, or creeps", "Trainer measures micro-management rotation across micro units", "Tab -> cast creep stun -> tab -> main hero", 90),
            ("1", "pc", "Item Slot 1 / Blink Dagger", "آیتم ۱ / بلینک دگر", "Activates primary utility item or instant Blink Dagger", "Trainer verifies blink escape reaction time (<120ms) upon taking damage", "Blink out within 3s damage disable window", 40),
            ("2", "pc", "Item Slot 2 / BKB", "آیتم ۲ / بی‌کی‌بی", "Activates Black King Bar spell immunity", "Trainer checks pre-emptive BKB pop before enemy disables land", "Pop BKB -> initiate team fight", 60),
        ]),
        ("lol", [
            ("q", "pc", "Primary Skill Q", "مهارت اصلی Q", "Casts champion primary damage or skillshot ability", "Trainer measures skillshot aim deviation and minion collision bypass", "Thread skillshot through minion wave", 110),
            ("w", "pc", "Utility / Defensive Skill W", "مهارت دوم W", "Casts shield, crowd control, or zone control ability", "Trainer evaluates defensive cooldown interception against enemy dives", "Cast W to absorb incoming burst combo", 120),
            ("e", "pc", "Mobility / Engage Skill E", "مهارت حرکتی E", "Dashes, repositions, or pulls target", "Trainer measures animation-cancel chaining into Flash", "Cast E -> Flash mid-animation to extend range", 90),
            ("r", "pc", "Ultimate Skill R", "مهارت التیمیت R", "Unleashes champion signature ultimate", "Trainer checks level 6 / 11 / 16 power spike execution", "Confirm ally CC -> unleash R finisher", 190),
            ("d", "pc", "Summoner Spell 1 (Flash)", "اسپل سامنر ۱ (فلش)", "Instant 400-unit blink in cursor direction", "Trainer measures reaction flash evasion against lethal skillshots", "Flash over wall to break vision", 40),
            ("f", "pc", "Summoner Spell 2 (Ignite/Teleport)", "اسپل سامنر ۲", "Applies true damage and grievous wounds, or teleports to lane", "Trainer monitors ignite kill threshold calculations", "Apply ignite early in trade to cut healing by 50%", 70),
            ("a", "pc", "Attack Move Click", "اتک موو", "Attacks nearest target to cursor while maintaining optimal range", "Trainer evaluates kite rhythm (Orb Walking) at max auto-attack range", "Attack move -> click away -> attack move", 80),
            ("4", "pc", "Trinket Ward / Vision", "وارد دیدبانی", "Places stealth ward to reveal fog of war", "Trainer monitors deep river ward placement timing before objective spawn", "Place ward in enemy jungle cross-path 60s before Dragon", 100),
        ]),
        ("starcraft", [
            ("a", "pc", "Attack Move", "اتک موو", "Orders selected army units to attack all hostile targets along path", "Trainer monitors concaves and stutter-step kiting frequency", "Move backwards -> A-click ground -> move backwards", 75),
            ("s", "pc", "Stop Command", "توقف", "Halts unit movement and locks firing on nearest target", "Trainer checks siege tank and lurker positioning holds", "Hold position against incoming banelings", 60),
            ("h", "pc", "Hold Position", "ثابت ماندن", "Prevents units from pursuing retreating enemies out of formation", "Trainer evaluates choke-point wall hold discipline", "Zealot hold position in wall gap", 50),
            ("1", "pc", "Control Group 1 (Main Army)", "گروه ۱ (ارتش اصلی)", "Selects bound primary army units", "Trainer measures hotkey switching APM (actions per minute)", "Select group 1 -> reposition front line", 40),
            ("2", "pc", "Control Group 2 (Spellcasters)", "گروه ۲ (یونیت‌های جادوگر)", "Selects high-value casters (High Templar, Infestor, Ghost)", "Trainer tests EMP, Storm, and Fungal Growth micro execution", "Select group 2 -> Storm enemy clump -> group 1 pull back", 65),
            ("4", "pc", "Control Group 4 (Production)", "گروه ۴ (تولید واحد)", "Selects all Town Halls / Barracks / Gateways / Hatcheries", "Trainer measures macro production cycle cadence without looking away from combat", "Tap 4 -> queue workers/army -> back to fight", 55),
        ]),
    ]

    for gid, action_list in strategy_games:
        for bid, plat, l_en, l_fa, norm_en, trial_en, combo_en, t_ms in action_list:
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": plat,
                "button_id": bid,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })

    # 5. Sports & Fighting (Tekken 8, Street Fighter 6, eFootball, NBA 2K, Rocket League)
    sports_fighting = [
        ("tekken-8", [
            ("square", "ps5", "Left Punch (1)", "مشت چپ (۱)", "Fastest standing jab (i10 frames)", "Trainer measures frame advantage (+1 on block, +8 on hit) and hit-confirming", "1 -> 1 -> 2 basic string", 100),
            ("triangle", "ps5", "Right Punch (2)", "مشت راست (۲)", "Heavier right punch for combo starters", "Trainer evaluates duck-and-launch punishers on opponent highs", "Crouch under high jab -> 2 launch", 120),
            ("cross", "ps5", "Left Kick (3)", "لگد چپ (۳)", "Mid/low utility kick for space control", "Trainer checks poke range spacing and counter-hit timing", "3 poke at tip range", 130),
            ("circle", "ps5", "Right Kick (4)", "لگد راست (۴)", "Heavy homing kick or sweep", "Trainer evaluates homing properties against opponent sidestepping", "Opponent sidesteps -> press 4 to catch", 140),
            ("r1", "ps5", "Heat Burst / Heat Engager", "فعالسازی حالت Heat", "Activates Heat mode with armored hit or executes Heat Dash", "Trainer checks Heat timer preservation and Heat Smash finisher window", "Heat Burst -> dash in -> 50/50 mixup", 80),
            ("r2", "ps5", "Rage Art", "ضربه نهایی ریج آرت", "Cinematic armored comeback super when HP is below 25%", "Trainer monitors block-punish windows (-15 on block) before raw Rage Art usage", "Block enemy unsafe launcher -> instant Rage Art", 90),
            ("l1", "ps5", "Special Style Toggle", "تغییر سبک کمبو", "Toggles auto-combo accessibility overlay", "Trainer confirms standard manual execution proficiency", "Manual execution mastery check", 0),
        ]),
        ("street-fighter-6", [
            ("square", "ps5", "Light Punch (LP)", "مشت سبک", "4-frame defensive jab", "Trainer measures mash interrupt on enemy pressure gaps", "Crouch LP -> crouch LP -> special cancel", 65),
            ("triangle", "ps5", "Medium Punch (MP)", "مشت متوسط", "Core neutral poke and drive rush buffer button", "Trainer measures Drive Rush cancel buffer input window", "Crouch MP -> tap forward+forward into Drive Rush", 80),
            ("r1", "ps5", "Heavy Punch (HP)", "مشت سنگین", "High-damage combo ender and crush counter", "Trainer checks anti-air Heavy Punch timing on jump-ins", "Anti-air HP on opponent jump-in arc", 95),
            ("cross", "ps5", "Light Kick (LK)", "لگد سبک", "Fast low check to open standing opponents", "Trainer measures tick throw setups from Light Kick", "Light Kick -> forward throw mixup", 70),
            ("circle", "ps5", "Medium Kick (MK)", "لگد متوسط", "Low forward poke for footsies control", "Trainer measures footsies whiff punishment at max tip range", "Whiff punish enemy poke with Crouch MK", 85),
            ("r2", "ps5", "Heavy Kick (HK)", "لگد سنگین", "Maximum damage sweep or launcher", "Trainer tracks knockdown advantage and safe-jump setups", "Hard knockdown HK -> safe jump", 110),
            ("l1", "ps5", "Drive Impact (HP+HK)", "درایو ایمپکت", "Absorbs up to 2 hits with hyper-armor and wallsplats on hit/block", "Trainer evaluates counter-Drive Impact reaction window (under 26 frames)", "See enemy green glow -> instant Drive Impact reaction", 430),
            ("l2", "ps5", "Drive Parry (MP+MK)", "درایو پری", "Parries incoming high, low, and cross-up attacks; restores Drive Gauge", "Trainer tests Perfect Parry 2-frame window on wake-up", "Tap Drive Parry exactly 2 frames before impact", 33),
        ]),
        ("efootball", [
            ("cross", "ps5", "Ground Pass / Pressure", "پاس کوتاه / پرس", "Executes short ground pass or initiates defensive close-down", "Trainer measures first-touch pass body orientation and pressure angle", "Pass -> direct stick toward space", 90),
            ("circle", "ps5", "Lofted Pass / Sliding Tackle", "پاس هوایی / تکل بلند", "Sends high trajectory cross or slides to intercept ball", "Trainer evaluates sliding tackle foul risk inside the box", "Cross circle at back-post run", 130),
            ("square", "ps5", "Shoot / Clear", "شوت / دور کردن توپ", "Shoots on goal or clears ball from danger zone", "Trainer monitors shot power gauge calibration (50-70%)", "Power bar 60% -> aim far post", 120),
            ("triangle", "ps5", "Through Ball / GK Rush", "پاس عمقی / خروج دروازه‌بان", "Thread through ball into runner's path or charges goalkeeper", "Trainer tests passing lane vector accuracy behind defensive line", "Thread through ball as striker breaks offside trap", 110),
            ("r2", "ps5", "Dash / Sharp Touch", "دویدن سرعتی / لمس تیز توپ", "Sprints with ball or flick right stick for explosive Sharp Touch burst", "Trainer measures Sharp Touch timing past defender tackle lunge", "Hold R2 -> flick stick for burst past defender", 100),
            ("l2", "ps5", "Match-up Defense", "دفاع مچ‌آپ", "Stands ground in jockey stance with intercept legs ready", "Trainer measures match-up positioning to cut passing lanes without committing", "Hold L2 -> track passing lane", 90),
            ("r1", "ps5", "Finesse Dribble / Stunning Command", "دریبل ریز / حرکت قدرتی", "Close control dribble; hold with Pass/Shoot for Stunning Shot/Pass", "Trainer tests Stunning Shot wind-up space requirement", "Clear 2 meters of space -> R1+Square Stunning Shot", 160),
        ]),
        ("rocket-league", [
            ("circle", "ps5", "Boost", "بوست نیترو", "Expends boost meter for explosive acceleration and aerial flight", "Trainer monitors supersonic speed transition (2200 uu/s) and feathering efficiency", "Feather boost in short taps to maintain supersonic speed", 60),
            ("cross", "ps5", "Jump / Dodge / Flip", "پرش / داج / فلیپ", "Jumps off surface; double tap with direction stick for directional dodge", "Trainer measures speedflip 45-degree cancel latency (within 50ms)", "Diagonal flip -> pull stick opposite to cancel flip", 45),
            ("square", "ps5", "Powerslide / Air Roll", "دریفت / چرخش هوایی", "Enables sharp handbrake ground turns and free air orientation", "Trainer evaluates landing recovery on all 4 wheels for momentum conservation", "Hold powerslide when landing sideways", 70),
            ("triangle", "ps5", "Ball Cam Toggle", "تغییر زاویه دوربین به توپ", "Toggles camera lock between ball trajectory and car front", "Trainer tracks ball cam flick timing during boost pad pickups", "Flick off ball cam for 0.5s to align boost pad -> flick back", 40),
            ("l1", "ps5", "Directional Air Roll Left", "چرخش هوایی به چپ", "Dedicated left rotation roll around car longitudinal axis", "Trainer measures tornado spin adjustments for aerial double touches", "Jump -> boost -> hold L1 for aerial vector control", 80),
            ("r1", "ps5", "Directional Air Roll Right", "چرخش هوایی به راست", "Dedicated right rotation roll around car longitudinal axis", "Trainer tests directional air roll recovery and ceiling shots", "Ceiling drop -> Air Roll Right -> flip reset", 80),
        ]),
    ]

    for gid, action_list in sports_fighting:
        for bid, plat, l_en, l_fa, norm_en, trial_en, combo_en, t_ms in action_list:
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": plat,
                "button_id": bid,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })
            if plat == "ps5":
                xbox_id = {"r2": "rt", "l2": "lt", "r1": "rb", "l1": "lb", "cross": "a", "circle": "b", "square": "x", "triangle": "y"}.get(bid, bid)
                buttons.append({
                    "kind": "button_action",
                    "game_id": gid,
                    "platform": "xbox",
                    "button_id": xbox_id,
                    "label_en": l_en,
                    "label_fa": l_fa,
                    "normal_action_en": norm_en,
                    "normal_action_fa": norm_en,
                    "trial_behavior_en": trial_en,
                    "trial_behavior_fa": trial_en,
                    "combo_context_en": combo_en,
                    "combo_context_fa": combo_en,
                    "timing_ms": t_ms,
                })

    # 6. Action / Story / RPG / Sandbox (Minecraft, Elden Ring, God of War, RE4, TLOU2, Uncharted, AC, Cyberpunk, RDR2, Genshin)
    story_rpg = [
        ("minecraft", [
            ("mouse1", "pc", "Mine / Attack", "کندن / حمله", "Breaks blocks or strikes hostile mobs with weapon", "Trainer measures 1.9 combat cooldown sweep cadence for maximum DPS", "Wait for sweep meter charge (0.6s) -> strike", 80),
            ("mouse2", "pc", "Place / Use Item / Shield", "گذاشتن / استفاده / سپر", "Places held block, consumes food, or raises shield", "Trainer tests shield raise reaction against skeleton arrows and creeper blasts", "Raise shield before arrow impact", 90),
            ("space", "pc", "Jump / Critical Hit", "پرش / ضربه کریتیکال", "Jumps terrain or time falling attack for 150% critical damage", "Trainer measures jump apex descent attack window for critical strikes", "Jump -> strike enemy while descending", 100),
            ("ctrl", "pc", "Sprint", "دویدن سریع", "Initiates sprint with increased hunger drain", "Trainer measures sprint-jump momentum pacing for 3-block and 4-block parkour", "Sprint -> jump at block edge", 110),
            ("shift", "pc", "Sneak / Safe Walk", "خم شدن / راه رفتن ایمن", "Prevents falling off block edges and hides player nametag", "Trainer checks edge-placement bridge speed while toggling sneak", "Hold shift -> place block on outer edge -> release", 60),
            ("e", "pc", "Inventory", "اینونتوری", "Opens 36-slot player inventory and crafting grid", "Trainer measures hotbar organization and quick-crafting speed", "Shift-click to quick-transfer stacks", 50),
            ("f", "pc", "Swap Off-Hand", "سوئیچ به دست دوم", "Swaps item between main hand and off-hand slot (e.g. Shield, Totem, Torches)", "Trainer monitors Totem of Undying off-hand readiness in hardcore combat", "Keep Totem or Shield in off-hand", 40),
        ]),
        ("god-of-war", [
            ("r1", "ps5", "Light Attack", "ضربه سبک", "Fast Leviathan Axe or Blades of Chaos sweep", "Trainer checks combo string timing and stun bar accumulation", "R1 -> R1 -> R1 combo", 90),
            ("r2", "ps5", "Heavy Attack / Cleave", "ضربه سنگین", "High stagger overhead cleave or crowd-clearing smash", "Trainer measures charge cleave windup against enemy hyper-armor", "Hold R2 for execution cleave", 130),
            ("l1", "ps5", "Block / Shield Parry", "دفاع / پری با سپر", "Raises Guardian Shield; tap before impact for perfect parry", "Trainer evaluates 120ms parry window against yellow-ring attacks", "Tap L1 right before strike impacts shield", 120),
            ("l2", "ps5", "Aim Axe Throw", "هدف‌گیری پرتاب تبر", "Aims Leviathan Axe for ranged throw at weak points or realm bells", "Trainer checks reticle tracking on blue Nornir bell targets", "Aim L2 -> throw R1/R2 -> press triangle to recall", 100),
            ("triangle", "ps5", "Recall Axe / Weapon Element", "فراخوانی تبر / شارژ سلاح", "Recalls thrown Leviathan Axe to Kratos's hand; catches hit enemies on return path", "Trainer calculates axe return trajectory for back-hit damage", "Position enemy between Kratos and lodged axe -> recall", 85),
            ("circle", "ps5", "Interact / Stun Grab", "تعامل / فینیشر استرانگ", "Performs brutal R3/Circle finisher on fully stunned enemies", "Trainer monitors enemy stun bar fill rate", "Fill stun bar -> press circle for instant kill", 90),
            ("cross", "ps5", "Dodge / Roll", "فرار / غلت زدن", "Quick step on tap; double tap for evasive roll", "Trainer checks red-ring attack dodge timing (unblockable strikes)", "Double tap cross to roll clear of red-ring slam", 95),
            ("l3_r3", "ps5", "Spartan Rage", "خشم اسپارتان", "Activates invincible Spartan Rage mode with health regeneration", "Trainer tests Spartan Rage pop as an emergency interrupt when hit", "Press L3+R3 immediately upon taking heavy stagger", 60),
        ]),
        ("resident-evil-4", [
            ("l1", "ps5", "Knife Parry", "پری با چاقو", "Raises combat knife to deflect incoming chainsaw, axe, or grab attacks", "Trainer measures perfect parry window (100ms) to preserve knife durability", "Tap L1 when attack swing begins -> counter stagger", 100),
            ("l2", "ps5", "Aim Firearm", "هدف‌گیری سلاح", "Aims handgun, shotgun, or rifle laser/crosshair", "Trainer evaluates laser reticle bloom convergence for maximum critical hit chance", "Wait for reticle to focus -> fire for 3x crit rate", 110),
            ("r2", "ps5", "Fire / Slash", "شلیک / ضربه چاقو", "Fires aimed firearm or executes quick knife slash", "Trainer tests headshot/kneecap stagger consistency", "Aim for head -> stagger enemy", 80),
            ("cross", "ps5", "Action / Melee Kick", "ضربه لگد چرخشی", "Delivers devastating roundhouse kick or suplex on staggered targets", "Trainer evaluates crowd-clearing collision radius of melee kick", "Shoot knee -> sprint in -> press cross for roundhouse kick", 90),
            ("circle", "ps5", "Crouch / Dodge Grab", "نشستن / فرار از چنگال", "Ducks under thrown weapons or evades boss sweeping arms", "Trainer monitors prompt reaction speed (<200ms) on sweep attacks", "Dodge prompt appears -> press circle instantly", 85),
            ("square", "ps5", "Reload", "تعویض خشاب", "Reloads weapon with authentic manual animation", "Trainer checks ammo capacity before entering high-density encounters", "Reload inside safe room or behind barrier", 140),
            ("r3", "ps5", "Quick Turn 180", "چرخش ۱۸۰ درجه سریع", "Flicks camera and Leon's body 180 degrees backward", "Trainer measures rapid repositioning when surrounded by Ganados", "Pull back on left stick + tap R1/R3 for instant turn", 50),
        ]),
        ("the-last-of-us-2", [
            ("l1", "ps5", "Dodge", "فرار و جاخالی", "Dodges melee swings, infected lunges, and clicker grabs", "Trainer measures dodge timing against sequential 3-hit melee combos", "Watch swing wind-up -> tap L1 -> counter strike", 95),
            ("circle", "ps5", "Crouch / Prone", "نشستن / سینه‌خیز", "Crouches on tap; holds to go fully prone in tall grass", "Trainer checks visibility indicator against enemy search lights and dogs", "Hold circle in grass -> crawl out of patrol cone", 110),
            ("r1", "ps5", "Listen Mode", "حالت شنیداری", "Activates heightened acoustic perception revealing enemy outlines through walls", "Trainer monitors listen mode scent trail tracking against guard dogs", "Hold R1 to scan room patrol paths", 80),
            ("l2", "ps5", "Aim Weapon", "هدف‌گیری سلاح", "Draws bow, pistol, or shotgun with weapon sway physics", "Trainer evaluates sway stabilization before releasing arrow", "Hold L2 -> steady aim -> release", 100),
            ("r2", "ps5", "Fire / Melee Strike", "شلیک / ضربه سلاح سرد", "Fires weapon or swings upgraded melee weapon", "Trainer tests brick/bottle stun combo into one-hit melee takedown", "Throw bottle -> stun -> sprint in with R2 melee", 85),
            ("triangle", "ps5", "Stealth Takedown / Interact", "کشتن مخفیانه / تعامل", "Grabs unaware human or infected for silent takedown", "Trainer evaluates approach angle behind enemy without making noise", "Approach from behind -> grab triangle -> square shiv", 90),
        ]),
        ("uncharted-4", [
            ("l1", "ps5", "Grappling Hook", "طناب قلاب‌دار", "Throws grappling hook to swing across ravines or drop on enemies", "Trainer measures swing momentum and mid-air takedown trajectory", "L1 swing -> time release at peak -> drop takedown", 110),
            ("circle", "ps5", "Roll / Take Cover", "غلت زدن / پناه گرفتن", "Snaps to low/high cover or rolls away from grenades", "Trainer evaluates cover transition timing under heavy sniper fire", "Roll from cover to cover", 90),
            ("l2", "ps5", "Aim Weapon", "هدف‌گیری", "Precision crosshair zoom", "Trainer checks recoil stability while moving", "Snap aim to target", 100),
            ("r2", "ps5", "Fire / Blind Fire", "شلیک / شلیک بدون دید", "Fires weapon from shoulder or blind-fires from cover without exposing head", "Trainer tests blind fire suppression against rushing shotgunners", "Stay behind wall -> hold R2 blind fire", 85),
            ("square", "ps5", "Melee Strike", "ضربه فیزیکی", "Hand-to-hand combat punch combo", "Trainer evaluates dynamic environmental melee takedowns", "Punch enemy near wall for environmental smash", 95),
        ]),
        ("assassins-creed", [
            ("r2", "ps5", "Parkour / Sprint", "پارکور / دویدن آزاد", "High profile sprint and free-running climb up buildings", "Trainer checks wall-eject angle precision to reach higher handholds", "Sprint up wall -> flick stick right + cross to eject", 100),
            ("square", "ps5", "Hidden Blade / Attack", "خنجر پنهان / حمله", "Silent assassination from stealth or primary weapon slash", "Trainer evaluates assassination prompt distance and line-of-sight checks", "Approach from behind -> tap square for instant kill", 90),
            ("l1", "ps5", "Eagle Vision / Tools", "دید عقاب / ابزارها", "Activates target tagging eagle vision or deploys smoke bomb", "Trainer monitors smoke bomb escape latency when surrounded by guards", "Throw smoke bomb -> parkour to rooftops", 80),
            ("l2", "ps5", "Parry Counter", "پری و ضدحمله", "Parries incoming enemy attack with window for instant counter-kill", "Trainer measures parry window against heavy weapon swings", "Wait for guard attack flash -> tap L2 -> counter", 110),
            ("circle", "ps5", "Crouch / Social Stealth", "نشستن / استتار اجتماعی", "Crouches in haystacks/bushes or blends with monk clusters", "Trainer checks guard detection meter decay while blending", "Blend with crowd to lose wanted level", 70),
        ]),
        ("genshin", [
            ("square", "ps5", "Normal / Charged Attack", "حمله معمولی / شارژی", "Delivers 5-hit sword string or holds for charged stamina attack", "Trainer measures animation-cancel sprint dash on final attack string", "3 normal attacks -> jump/dash cancel backswing", 85),
            ("r2", "ps5", "Elemental Skill (E)", "مهارت عنصری (E)", "Unleashes character signature elemental attack or buff", "Trainer evaluates Elemental Reaction application (Vaporize, Melt, Quicken)", "Apply Hydro -> switch -> Pyro skill for 2x Vaporize", 110),
            ("triangle", "ps5", "Elemental Burst (Q)", "قدرت نهایی التیمیت (Q)", "Triggers cinematic elemental burst with invulnerability frames (i-frames)", "Trainer tests burst i-frame dodging through lethal boss sweeps", "Time Elemental Burst during boss ground slam to take zero damage", 150),
            ("r1", "ps5", "Sprint / Dash I-Frame", "دویدن / دش ضدضربه", "Consumes stamina for fast burst sprint with 200ms invulnerability window", "Trainer measures double-dash dodge cadence", "Dash through incoming projectile wave", 70),
            ("dpad_up", "ps5", "Party Switch 1", "سوئیچ به یار ۱", "Instant rotation swap to party member 1", "Trainer measures team rotation cycling cadence (under 1.5s per character)", "Skill -> switch -> Skill -> switch -> Burst", 60),
            ("dpad_right", "ps5", "Party Switch 2", "سوئیچ به یار ۲", "Instant rotation swap to party member 2", "Trainer checks buff snapshotting window on swap", "Buff field active -> switch to main DPS", 60),
            ("dpad_down", "ps5", "Party Switch 3", "سوئیچ به یار ۳", "Instant rotation swap to party member 3", "Trainer verifies battery energy particle absorption by main DPS", "Generate particles -> switch to carry to catch energy", 60),
            ("dpad_left", "ps5", "Party Switch 4", "سوئیچ به یار ۴", "Instant rotation swap to party member 4", "Trainer measures full 4-character burst rotation loop duration", "Cycle all 4 bursts inside 15-second DPS window", 60),
        ]),
    ]

    for gid, action_list in story_rpg:
        for bid, plat, l_en, l_fa, norm_en, trial_en, combo_en, t_ms in action_list:
            buttons.append({
                "kind": "button_action",
                "game_id": gid,
                "platform": plat,
                "button_id": bid,
                "label_en": l_en,
                "label_fa": l_fa,
                "normal_action_en": norm_en,
                "normal_action_fa": norm_en,
                "trial_behavior_en": trial_en,
                "trial_behavior_fa": trial_en,
                "combo_context_en": combo_en,
                "combo_context_fa": combo_en,
                "timing_ms": t_ms,
            })
            if plat == "ps5":
                xbox_id = {"r2": "rt", "l2": "lt", "r1": "rb", "l1": "lb", "cross": "a", "circle": "b", "square": "x", "triangle": "y"}.get(bid, bid)
                buttons.append({
                    "kind": "button_action",
                    "game_id": gid,
                    "platform": "xbox",
                    "button_id": xbox_id,
                    "label_en": l_en,
                    "label_fa": l_fa,
                    "normal_action_en": norm_en,
                    "normal_action_fa": norm_en,
                    "trial_behavior_en": trial_en,
                    "trial_behavior_fa": trial_en,
                    "combo_context_en": combo_en,
                    "combo_context_fa": combo_en,
                    "timing_ms": t_ms,
                })

    return buttons


# Multi-Layer Training Records across all games
def build_multi_layer_records() -> list[dict]:
    records: list[dict] = []

    # Comprehensive layer templates for all major genres
    catalog_deep_data = {
        "overwatch-2": {
            "genre": "hero_shooter",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("High-Ground Positioning & Crossfire Angles", "Controlling vertical high ground gives hitscan heroes (Soldier: 76, Ashe, Cassidy) natural headshot angles and provides automatic partial-cover by simply stepping back from the ledge."),
                ("Ultimate Economy & Combo Synergy", "Never invest more than 2 ultimates into a won fight. Track enemy support defensive cooldowns (Lucio Beat, Zenyatta Transcendence, Kiriko Suzu) before committing offensive ultimates like Graviton Surge or Nanoblade."),
                ("Tank Space Creation & Corner Brawling", "Tanks dictate the engagement line. Use natural map geometry and corners rather than burning all defensive barriers in the open. When your tank claims a corner, DPS must immediately push into the newly created sightlines."),
                ("Support Peel & Anti-Dive Protocol", "When enemy flankers (Tracer, Genji, Sombra) dive your backline support duo, maintain 15-meter proximity so supports can heal each other. Utilize displacement abilities to break flanker momentum."),
            ],
            "maps": [
                ("King's Row (Hybrid)", "Streets phase choke point requires Reinhardt/Sigma shield rotation around the pub corner; flank routes through the hotel allow Tracer/Reaper to split defensive focus."),
                ("Esperança (Push)", "The winding center hill offers extensive high-ground bridges; controlling the bridge overlook secures complete sightline dominance over the robot payload path."),
                ("Circuit Royal (Escort)", "Uphill first checkpoint rewards long-range snipers (Widowmaker, Hanzo, Sigma); attackers must utilize the interior museum corridors to clear high ground without taking open road fire."),
            ],
            "tactics": [
                ("Dive Composition Execution", "Winston or D.Va initiates by leaping directly onto isolated targets, followed synchronously by Tracer/Genji. Target discorded or debuffed heroes and exit using defensive mobility before enemy counter-rotates."),
                ("Brawl & Rush Speed Envelopment", "Reinhardt, Mei, Reaper with Lucio speed boost. Break through enemy choke points at maximum velocity to force close-quarters brawls where high-damage shotguns and hammers out-DPS ranged heroes."),
            ],
            "controls": [
                ("Hero-Specific Keybind Customization", "Set Lucio Jump to Right Click or Mousewheel Down for fluid wall-riding; enable Allied Health Bars on all heroes; configure Tracer Blink to Right Click for uninterrupted thumb aim."),
                ("Sensitivity & Crosshair Optimization", "Hitscan DPS benefit from lower DPI (800 DPI, 4.0-5.0 in-game sensitivity) for micro-corrections, while tracking and melee tanks (Winston, Rein) benefit from higher sensitivity for 360-degree sweeps."),
            ],
            "qa": [
                ("How do I counter a dominant enemy Pharah-Mercy combo?", "Switch to dual hitscan (Ashe + Cassidy or Soldier: 76) with D.Va or Baptiste. Focus the Mercy first to cut off healing and damage boosts; without Mercy, Pharah cannot maintain aggressive airspace."),
                ("What is the best way to deal with enemy Sombra hack and EMP?", "Stay spaced 12+ meters apart to prevent multi-man EMPs. Kiriko Protection Suzu cleanses hack and virus effects; deploy spy-checking sprays into choke points to reveal stealth."),
            ],
            "links": [
                ("Overwatch 2 Competitive Patch Notes Archive", "https://overwatch.blizzard.com/en-us/news/patch-notes/"),
                ("Overwatch League Pro VOD Analysis Vault", "https://overwatchleague.com/"),
            ]
        },
        "rainbow-six-siege": {
            "genre": "tactical_shooter",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Soft Wall Destruction & Vertical Play", "Floors and ceilings above bomb sites are mostly destructible. Sledge, Buck, and Ram can open ceiling beams from above, forcing defenders out of anchor positions behind reinforced shields."),
                ("Pixel Peeks & Crosshair Placement", "Angle your sightline through a 1-inch bullet hole or door barricade crack. Keep reticle permanently locked at crouch-head height (1.2 meters) when holding angles against common push routes."),
                ("Drone Economy & Pre-Placement", "Never throw away your prep-phase drone into the objective room. Park drones in common defender flank routes (e.g. Red Stairs, Skylight) to act as static security cameras during execute."),
                ("Sound Cues & Footstep Triangulation", "Sound travels through the shortest physical opening in Siege. Punch a single hole in barricades or soft walls to allow sound waves to travel directly, alerting you to silent-crouch flankers."),
            ],
            "maps": [
                ("Clubhouse (Competitive Classic)", "CCTV / Cash site defense relies on holding Garage rafters and Red Stairs. Attackers require Maverick or Thermite to breach the exterior Cash wall while clearing rafters with frag grenades."),
                ("Oregon (Anchor Essential)", "Laundry / Supply closet basement defense demands Mira window placements and an active Kaid / Bandit trick on the main Hatch to deny fast vertical drops."),
                ("Bank (Long Sightlines)", "Lobby and Skylight present long sniper angles; basement Lockers require hard breach coordination across Blue Stairs, Server Room, and Elevator shaft."),
            ],
            "tactics": [
                ("Hard Breach Coordination Protocol", "Thermite/Ace + Thatcher/Impact EMP + soft breacher. Disable anti-breach batteries (Bandit/Mute), breach exterior reinforced wall, smoke plant line, and plant defuser behind monty shield."),
                ("Roamer Delay & Wasted Time Meta", "Roamers (Jager, Vigil, Solis) must not prioritize getting 3 kills; their primary job is burning 2 minutes off the attack clock by forcing attackers to drone every corner before reaching site."),
            ],
            "controls": [
                ("Lean Without Aiming Setup", "Configure PC lean keys to Q and E or swap to mouse thumb buttons; on console ensure sensitivity curve is set to Updated with lower deadzones (5%) for micro-recoil control."),
                ("Aspect Ratio & FOV Advantage", "Most competitive pros utilize 4:3 or 16:10 aspect ratio with 84-90 FOV; this widens character models horizontally, making distant pixel heads significantly easier to hit."),
            ],
            "qa": [
                ("How do I effectively Bandit Trick reinforced walls?", "Listen closely to Thermite charge attachment sound (hissing spark). Place shock battery right as the audio cue starts; do not wait for the explosion animation."),
                ("How do I counter Clash shields without dying?", "Coordinate a crossfire. One player baits Clash's taser while a flanker shoots her exposed legs; or use Capitao fire bolts, Kali sniper lance, or impact EMPs to stagger her shield."),
            ],
            "links": [
                ("Ubisoft R6 Siege Designer Notes & Balancing", "https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates"),
                ("R6 Siege Operator Counter Index", "https://rainbowsix.fandom.com/wiki/Rainbow_Six_Siege_Wiki"),
            ]
        },
        "minecraft": {
            "genre": "sandbox",
            "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"],
            "mechanics": [
                ("1.9+ Weapon Sweep & Critical Timing", "Swords feature an attack recharge meter; striking before full recharge drastically reduces damage and disables sweep attacks. Axes deal massive single-target damage and disable raised shields for 5 seconds."),
                ("Redstone Quasi-Connectivity & Tick Delays", "In Java edition, pistons can be powered indirectly by blocks diagonally above them (quasi-connectivity), enabling compact flying machines, item sorters, and high-speed automated farms."),
                ("Water Bucket MLG & Fall Damage Negation", "Placing a water source block on the exact block you land on within 1 tick completely negates all kinetic fall damage from any height, including 256-block Nether roof drops."),
                ("Nether Portal Linking Geometry", "1 block in the Nether equals 8 blocks in the Overworld horizontally. Coordinates must be divided by 8 (X and Z) when building paired portal travel hubs to prevent accidental link crossover."),
            ],
            "maps": [
                ("The Nether Fortress & Bastion Remnants", "Hostile structures in the Nether containing Blaze spawners, Nether Wart, and Piglin Brutes. Critical for brewing stands, speedrunning pearls, and Netherite upgrade smithing templates."),
                ("Stronghold & The End Realm", "Subterranean stone brick maze located via Eyes of Ender; leads to the End Portal, Ender Dragon boss arena, and outer End Cities housing Elytra wings and Shulker boxes."),
                ("Ancient City (Deep Dark)", "Deep subterranean biome (-52 Y level) infested with Sculk Shriekers and the Warden. Contains Swift Sneak enchantments, Silence armor trims, and Echo Shards."),
            ],
            "tactics": [
                ("Hardcore Survival Base Protocol", "Encase villager trading halls in stone bricks; maintain automated iron farms and villager breeder; keep backup Totems of Undying in hotbar slot 9 and off-hand slot at all times."),
                ("Ender Dragon Speedrun One-Cycle", "Place explosive beds on top of obsidian bedrock pillar while the dragon perches; place a single block between you and the bed to absorb blast damage while dealing 25% dragon HP per bed explosion."),
            ],
            "controls": [
                ("F3 Debug Screen Master Coordinates", "Press F3 to inspect exact X Y Z coordinates, targeted block type, local biome, light levels (keep above 0 to prevent mob spawns), and entity count radar."),
                ("Hotbar Keybind Accessibility", "Bind hotbar slots 1-5 to standard numbers, slot 6 to Q, slot 7 to F, slot 8 to mouse thumb 1, slot 9 (Water/Totem) to mouse thumb 2 for instant panic access."),
            ],
            "qa": [
                ("How do I avoid summoning the Warden in Ancient Cities?", "Walk only while holding shift (sneaking); never trigger 4 Sculk Shriekers; throw snowballs or shoot arrows in opposite directions to divert Warden acoustic tracking."),
                ("What is the best way to get infinite Mending enchantment books?", "Trap a zombie and a villager with a lectern workstation; repeatedly break and place the lectern until Mending appears as the level 1 trade; cure zombie villager for 1-emerald discount."),
            ],
            "links": [
                ("Minecraft Official Technical Wiki", "https://minecraft.wiki/"),
                ("Minecraft Java Snapshot Changelog", "https://www.minecraft.net/en-us/article/minecraft-snapshot"),
            ]
        },
        "tekken-8": {
            "genre": "fighting",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Heat System Mechanics & Heat Dash", "Activating Heat via Heat Burst or Heat Engager grants chip damage on block and unlocks enhanced character moves. Heat Dash extends juggle combos by canceling engagers for huge carry."),
                ("Frame Advantage & Block Punish Tiers", "Moves leave players at plus or minus frames on block. -10 is punishable by 1,2 jabs; -12 by twin pistons/kicks; -14/15 by full hopkick launchers into 70+ damage aerial juggles."),
                ("Sidestep & Sidewalk Geometry", "3D movement bypasses linear attacks. Sidestep towards your opponent's weak side (e.g., Sidestep Left against Kazuya's Mishima wave dash) to cleanly evade godfists and hellsweeps."),
                ("Throw Breaks & Tech Windows", "Break generic throws with 1 or 2; command throws require matching hand inputs (Left hand 1 for Giant Swing, Right hand 2 for Tombstone, Both hands 1+2 for Shining Wizard)."),
            ],
            "maps": [
                ("Coliseum of Fate (Breakable Walls)", "Features multiple destructible stone pillars and wall blasts; wall carry combos break boundaries into secondary arenas for reset juggle scaling."),
                ("Yakushima (Nature Sanctuary)", "Expansive floor space with subtle slope dynamics; rewards space control and neutral whiff punishment over aggressive wall pin pressure."),
                ("Rebel Hangar (Floor Blast)", "Industrial hangar with destructible floor plates; executing high-impact slams triggers Floor Blast launches, adding 30+ bonus damage to combo enders."),
            ],
            "tactics": [
                ("Mishima Wave Dash 50/50 Mindgame", "Execute rapid forward-neutral-down-down/forward crouch dashes. Force opponent to choose between blocking low (punished by Electric Wind God Fist mid) or blocking mid (punished by Hellsweep low)."),
                ("Heat Gauge Resource Management", "Save Heat activation for combo extensions that confirm wall splat; avoid burning full Heat Smash on blocked opponents unless chip damage can confirm round kill."),
            ],
            "controls": [
                ("Arcade Stick & Hitbox Layout", "Standard layout maps LP (Square/1), RP (Triangle/2), LK (Cross/3), RK (Circle/4); bind L1 to 1+2, R1 to Heat, L2 to 3+4, R2 to Rage Art for zero-drop execution."),
                ("Just-Frame Electric Input", "Down-forward must be pressed on the exact same frame as Right Punch (2). Clean input yields blue spark Electric Wind God Fist with +5 on block advantage."),
            ],
            "qa": [
                ("How do I beat opponent continuous aggression and plus frames?", "Use Power Crush (armored mid attacks) to absorb incoming hits; execute dickjab (crouch punch 1) to interrupt highs; or sidestep into neutral block."),
                ("What does 'Tornado' mean in Tekken 8 combos?", "Tornado is the combo extender mechanic replacing Screw/Tailspin. Moves with Tornado properties spin opponents airborne, allowing dash-in wall carry follow-ups."),
            ],
            "links": [
                ("Tekken Official Frame Data & Patch Repository", "https://tk8.tekken-official.jp/"),
                ("Wavu Wiki Tekken 8 Frame Database", "https://wavu.wiki/"),
            ]
        },
        "street-fighter-6": {
            "genre": "fighting",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Drive Gauge & Burnout State", "6 green Drive bars manage all advanced mechanics. Depleting the gauge induces Burnout: character suffers chip damage, reduced movement, 4 extra frames of blockstun, and wall stun stun state."),
                ("Drive Rush Neutral Extension", "Tapping forward twice from parry (Raw Drive Rush) or canceling a special-cancelable normal attack into forward-forward gives +4 frames of advantage and massive forward momentum."),
                ("Drive Impact Armor & Reaction", "Absorbs 2 hits and crumples opponents on hit or wall-splats them on block. React within 26 frames with your own Drive Impact to punish with a full counter-crumple combo."),
                ("Perfect Parry 2-Frame Window", "Parrying on frame 1 or 2 triggers a screen freeze with 50% damage scaling, completely negating enemy plus-frame pressure and allowing an immediate turn steal."),
            ],
            "maps": [
                ("Metro City Downtown (Urban Stage)", "Standard competitive spacing arena with distinct wall boundaries; essential for practicing corner wall-splat setups and Drive Impact wall bounces."),
                ("Genbu Temple (Traditional Shrine)", "Clear ground markings provide visual indicators for max-range crouching medium kick pokes and fireball trap ranges."),
                ("Carrier Byron Taylor (Aircraft Deck)", "Dynamic industrial backdrop with level horizontal plane, ideal for high-precision footsies spacing and anti-air jump tracking."),
            ],
            "tactics": [
                ("Corner Pressure & Burnout Loop", "Trap opponent in corner while in Burnout. Alternate between plus-on-block heavy normals and unblockable Drive Impact wall-splats to secure guaranteed stun damage."),
                ("Footsies Buffering Strategy", "Walk back and forth at tip range of crouching medium kick. Input the normal and immediately buffer fireball or Drive Rush; if the normal whiffs, nothing comes out; if it touches, combo triggers."),
            ],
            "controls": [
                ("Classic vs Modern Control Scheme", "Classic offers 6 buttons with full normal attack repertoire and manual motion inputs; Modern provides one-button specials and auto-combos with a 20% raw damage penalty on manual specials."),
                ("Input Shortcuts for Dragon Punch (DP)", "Input forward, down, down-forward (623) or while crouching input down-forward, down, down-forward (323) for instant anti-air Shoryuken without standing up."),
            ],
            "qa": [
                ("How do I avoid burning out my Drive Gauge too fast?", "Stop raw Drive Rushing in neutral without hit confirmation; rely on normal parries to absorb multi-hit fireballs and recover meter; pace your OD specials."),
                ("How do I beat players who spam Drive Impact?", "Keep your pokes cancelable (use light attacks or cancelable medium kicks). Never commit to heavy non-cancelable normals in neutral unless baiting."),
            ],
            "links": [
                ("Capcom SF6 Buckler's Boot Camp Frame Data", "https://www.streetfighter.com/6/buckler/"),
                ("SuperCombo Street Fighter 6 Wiki", "https://wiki.supercombo.gg/w/Street_Fighter_6"),
            ]
        },
        "apex": {
            "genre": "battle_royale",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Tap-Strafing & Momentum Redirection", "By binding forward movement to mouse scroll wheel, players can execute up to 90 to 180-degree sharp aerial turns without losing horizontal momentum."),
                ("Supergliding 1-Frame Execution", "Pressing jump and crouch simultaneously on the exact frame a mantle animation finishes accelerates the legend to 400 u/s velocity across flat ground."),
                ("Wall Bouncing & Fatigue Bounce", "Jump into any vertical wall without pressing forward; press jump the instant your character touches the wall to launch outward. Fatigue bounce allows wall bounces from a standing start."),
                ("Armor Swapping Under Fire", "Death boxes refresh player shields to 100% instantly. Open a death box and click the shield slot within 0.2 seconds to turn a losing 1v2 fight around."),
            ],
            "maps": [
                ("World's Edge (Competitive Benchmark)", "Monument / Fragment center drop zones offer multi-story zip lines for zip-dancing; Skyhook and Lava Siphon provide defensive anchor positions for zone teams."),
                ("Storm Point (Vertical Scaling)", "Expansive island with gravity cannons and command center high-ground tunnels; demands Valkyrie or evac tower coordination for rotation over mountain spines."),
                ("Olympus (Open Highway & Phase Driver)", "Sleek floating city featuring trident vehicle transit, Bonsai Plaza rooftop battles, and Phase Runner teleportation loops."),
            ],
            "tactics": [
                ("Zone vs Edge Strategy", "Zone teams secure position in the final ring early using beacon scans and Wattson/Caustic/Catalyst setups; Edge teams play the perimeter, wiping trailing squads for red armor upgrades."),
                ("Bubble Fighting (Gibraltar / Bangalore Smoke)", "Dance between the inner and outer edge of protective barriers with Peacekeeper or Mastiff; shoot when passing the threshold and step back to cover during weapon pump."),
            ],
            "controls": [
                ("Scroll Wheel Keybind Optimization", "Bind 'Move Forward' to Scroll Wheel Up (enables tap-strafing) and 'Jump' to Scroll Wheel Down (enables effortless bunnyhopping and zip line bounces)."),
                ("Linear vs Classic Controller Settings", "Linear response curve with 4-3 sensitivity offers maximum close-range tracking smoothness for SMG one-clips, while Classic offers extra stability at long range."),
            ],
            "qa": [
                ("How do I improve my close-quarters PK shotgun consistency?", "Stop shooting while moving erratically; counter-strafe to zero velocity for half a second right as you pull the trigger to keep the star pellet spread tight on chest/head."),
                ("What is the fastest way to gain RP in Ranked?", "Prioritize placement points over early kills. Take safe drops, craft banners if a teammate dies, and look for third-party fights once the lobby reaches top 8."),
            ],
            "links": [
                ("Apex Legends Official News & Weapon Updates", "https://www.ea.com/games/apex-legends/news"),
                ("Apex Legends Status Tracker & Ranked Meta", "https://apexlegendsstatus.com/"),
            ]
        },
        "fortnite": {
            "genre": "battle_royale",
            "platforms": ["pc", "ps5", "xbox", "switch", "ios", "android"],
            "mechanics": [
                ("Piece Control Fundamentals", "Claiming walls, cones, and floors around an opponent before they react. Placing a cone inside an enemy box prevents them from building ramps, trapping them for an easy pump shot."),
                ("Double Edit & Triple Edit Sequencing", "Editing through floor and cone in rapid succession while running up a ramp; triple editing adds a vertical wall to protect head angle before swinging onto high ground."),
                ("Right-Hand Peek Advantage", "Because third-person camera sits over your right shoulder, editing a top-right triangle or window allows you to shoot an enemy while your body remains 90% concealed behind the wall."),
                ("Tarping in Moving Storm Surges", "Constructing connected metal/hardwood tunnels while sprinting forward in late-game moving zones to rotate without taking laser tags from surrounding high-ground towers."),
            ],
            "maps": [
                ("Battle Royale Island (Chapter 5+)", "Diverse POIs with underground weapon mod benches, train networks, and capture points providing instant gold and mythic boss medallions."),
                ("Pleasant Piazza & Restored Reels", "Dense urban stone architecture offering abundant early chest spawns, shotgun dueling angles, and rooftop mobility."),
                ("Fencing Fields & Mount Olympus", "High-tier mythic boss locations granting health/shield siphon medallions and mobility items like Icarus Wings or Shockwave Grenades."),
            ],
            "tactics": [
                ("Box Fighting & Mongraal Classic", "Break enemy wall -> replace with your own wall -> edit window or arch -> place cone inside box -> reset wall -> edit right-hand peek -> fire shotgun."),
                ("Storm Surge & Tag Preservation", "In competitive lobbies with 60+ players in zone 4, proactively tap distant players with assault rifles to maintain damage above the Storm Surge damage cutoff line."),
            ],
            "controls": [
                ("Edit on Release Calibration", "Enable 'Confirm Edit on Release' in game settings to automatically confirm edits upon letting go of left click, drastically reducing input latency on fast edits."),
                ("Optimal Keybind Layout", "Wall on Mouse Thumb 1, Ramp on Mouse Thumb 2, Floor on C or V, Cone on Left Shift. This keeps your WASD movement fingers completely free while building."),
            ],
            "qa": [
                ("How do I stop players from phasing through my wall when replacing it?", "Place a ramp or cone between you and the wall. If an opponent attempts to spray-phase through, your ramp blocks their bullet path and traps them inside your edit angle."),
                ("What is the best weapon loadout balance in competitive?", "1 Shotgun (Pump/Gatekeeper) + 1 Assault Rifle/DMR (Red Dot optic) + 1 Mobility item (Shockwaves/Fizz) + 2 Heal stacks (Big Pots + Medkits/Floppers)."),
            ],
            "links": [
                ("Epic Games Fortnite Competitive Hub", "https://www.epicgames.com/fortnite/competitive/en-US/home"),
                ("Fortnite Tracker Event Leaderboards", "https://fortnitetracker.com/"),
            ]
        },
        "dota2": {
            "genre": "moba",
            "platforms": ["pc"],
            "mechanics": [
                ("Creep Equilibrium & Lane Manipulation", "Block allied creep wave off spawn to pull battle line near your tower. Aggro enemy creeps by right-clicking enemy hero, dragging melee creeps onto your ranged creep for safe farm."),
                ("Jungle Camp Stacking & Pull Timing", "Strike neutral jungle creeps at xx:53 to xx:55 and walk away; this pulls creeps outside the spawn box right as the minute mark ticks, doubling or tripling camp gold value."),
                ("Roshan Pit & Tormentor Timers", "First Roshan spawns Aegis of the Immortal; subsequent deaths grant Cheese, Aghanim's Scepter, and Refresher Shard. Tormentors spawn at 20:00, granting free Aghanim's Shard to lowest net-worth support."),
                ("Tread Switching & Mana Optimization", "Switch Power Treads to Intelligence before casting spells (giving bonus mana pool); switch to Agility when using bottle/salve (increasing effective recovery %); switch to Strength in combat."),
            ],
            "maps": [
                ("New Frontiers Expanded Map", "Expanded 40% larger terrain featuring Twin Gates (instant corner-to-corner teleportation), Lotus Pools (health/mana consumables), and Watchtowers for team vision control."),
                ("Roshan Pit Relocation (Radiant/Dire Corners)", "Roshan walks between the Northwest (Night) and Southeast (Day) pits using Twin Gates; fighting around pits requires pre-warding the surrounding high-ground pillars."),
                ("Mid Lane & River Rune Spawns", "Water Runes spawn at 2:00 and 4:00; Power Runes (Double Damage, Haste, Invisibility, Arcane, Shield) spawn every 2 minutes starting at 6:00, dictating mid rotation ganks."),
            ],
            "tactics": [
                ("Smoke of Deceit Wrap & Roshan Bait", "Pop Smoke of Deceit to conceal entire team from enemy wards; path through enemy jungle high ground to catch core heroes isolated before contesting major objectives."),
                ("Split Push & Wave Pressure (Macro)", "Force enemy team to answer collapsing sidelanes before they can 5-man push high ground. Teleport Boots on elusive cores creates infinite map delay."),
            ],
            "controls": [
                ("Quickcast Settings & Camera Hotkeys", "Enable Quickcast on key abilities and items (Blink, Hex) for instant cursor execution; bind camera hotkeys to Top Rune, Bottom Rune, and Roshan pit for 1-button vision checks."),
                ("Unified Unit Orders", "Hold Ctrl while issuing a command to order all owned units (hero + illusions + summoned creeps) simultaneously without manual group selection."),
            ],
            "qa": [
                ("How do I deal with heavy magic burst teams?", "Build Black King Bar (BKB) on cores and Pipe of Insight on offlaners. Glimmer Cape and Mage Slayer apply significant spell damage reduction."),
                ("When should supports pull the small neutral camp?", "Pull the small camp at xx:17 or xx:47 when the creep wave has pushed beyond the river; this resets the wave right outside your safe lane carry's tower."),
            ],
            "links": [
                ("Dota 2 Official Gameplay Updates", "https://www.dota2.com/patches/"),
                ("DotaBuff Meta & Hero Win Rates", "https://www.dotabuff.com/"),
            ]
        },
        "lol": {
            "genre": "moba",
            "platforms": ["pc"],
            "mechanics": [
                ("Wave Freezing & Slow Pushing", "Leave 3-4 extra enemy caster minions alive outside your tower range; tank them briefly before your allied wave arrives to freeze the wave permanently, denying the enemy laner gold and XP."),
                ("Vision Denial & Control Wards", "Always carry 1-2 Control Wards to place in river pixel brushes or objective pits. Disabling enemy stealth wards prevents flank teleports and enables ambush setups."),
                ("Dragon Soul & Baron Buff Priority", "Securing 4 elemental drakes grants permanent Dragon Soul (Infernal, Mountain, Ocean, Cloud, Hextech, Chemtech). Baron Nashor grants hand of baron buff, empowering minion siege waves to melt enemy turrets."),
                ("Flash Combos & Skillshot Buffering", "Input your ability first, then press Flash mid-animation (e.g. Ahri Charm-Flash, Lee Sin Kick-Flash, Gragas Body Slam-Flash); this gives the enemy zero reaction time."),
            ],
            "maps": [
                ("Summoner's Rift (Top, Mid, Bot Lanes)", "Three primary lanes intersected by River and Jungle quadrants; terrain morphs dynamically based on which elemental drake claims the map."),
                ("Baron & Dragon River Pits", "Primary team fight arenas; walls can be flashed over or dashed through by mobile junglers for objective smite steals."),
                ("Jungle Quadrants & Scuttle Crab", "Top and bot river scuttle crabs provide movement speed shrines and unbreakable vision circles; tracking enemy jungler pathing starts with scuttle spawn timing (3:30)."),
            ],
            "tactics": [
                ("Cross-Map Trading Strategy", "When enemy team commits 4 players to dive your bot lane, do not blindly walk bot late; take Rift Herald / Voidgrubs top lane and trade down enemy top tier 1 and tier 2 turrets."),
                ("1-3-1 Split Push Formation", "Place solo laners with Teleport in Top and Bot sidelanes while mid and support control mid-wave vision. Forces enemy to split attention or lose base inhibitors."),
            ],
            "controls": [
                ("Player Attack Move on Left Click", "Bind 'Attack Move Click' to Left Click (with cursor priority enabled); this allows seamless Orb Walking (kiting) without accidentally misclicking the ground and walking into enemies."),
                ("Target Champions Only Toggle", "Bind 'Target Champions Only' to a comfortable key (e.g. Tilde ` or Space); toggling this prevents attacking minions, turrets, or neutral jungle monsters during tower dives."),
            ],
            "qa": [
                ("How do I beat hyper-carry assassins (Zed, Katarina, Akali)?", "Build defensive itemization early (Zhonya's Hourglass for AP, Guardian Angel for AD). Exhaust summoner spell cuts assassin burst damage by 35% during their combo."),
                ("What are Voidgrubs and when should teams prioritize them?", "Voidgrubs spawn at 5:00 in the Baron pit; killing them grants a permanent stacking damage-over-time true damage burn against enemy structures, accelerating turret plating destruction."),
            ],
            "links": [
                ("League of Legends Official Patch Notes", "https://www.leagueoflegends.com/en-us/news/game-updates/"),
                ("OP.GG League Champion Tier List & Builds", "https://www.op.gg/"),
            ]
        },
        "rocket-league": {
            "genre": "sports",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Speedflip Kickoff Technique", "Diagonal flip immediately canceled backward while holding directional air roll; produces fastest possible kickoff acceleration while boosting continuously through the flip."),
                ("Half-Flip Ground Recovery", "Backflip -> push left stick straight up to cancel flip -> tap air roll; instantly turns car 180 degrees backwards while maintaining full reverse momentum."),
                ("Wave-Dashing for Speed Preservation", "Jump low, tilt car back, let rear wheels touch the ground first, then front flip; pushes car forward with instant dodge speed without expending any boost meter."),
                ("Ceiling Shots & Flip Resets", "Driving onto the ceiling and falling off preserves your car's dodge timer indefinitely; touching all 4 wheels to the underside of the ball resets your flip in mid-air."),
            ],
            "maps": [
                ("Champions Field (Standard Arena)", "Standard regulation competitive stadium with flat floor, rounded corner curves, and standardized 100-boost pad layouts."),
                ("DFH Stadium (Day/Night)", "Iconic competitive arena with distinct ceiling beam markings aiding aerial depth perception and wall read angles."),
                ("Mannfield & Utopia Coliseum", "High contrast turf markings; grid lines on the grass help players gauge ball bounce trajectories and distance from opponent goal line."),
            ],
            "tactics": [
                ("Backpost Defensive Rotation", "Always enter your goal line from the post furthest away from the ball (the back post). This gives you a forward-facing camera angle covering the entire goalmouth with zero blind spots."),
                ("Shadow Defense & Delaying Attacks", "When caught as the last defender, do not dive in blindly. Drive backward at the same speed as the attacker (shadowing) to force them into an awkward shot before challenging."),
            ],
            "controls": [
                ("Controller Binding Recommendations", "Move Powerslide and Air Roll to L1/LB; move Boost to R1/RB; bind Directional Air Roll Left to Square/X and Right to Circle/B; keep Jump on Cross/A."),
                ("Camera Settings Standards", "FOV: 110, Distance: 260-280, Height: 90-110, Angle: -3.0 to -5.0, Stiffness: 0.40-0.50, Swivel Speed: 4.5-6.0. Turn off Camera Shake permanently."),
            ],
            "qa": [
                ("Why do I constantly run out of boost in matches?", "Stop burning full 100-boost on straightaways. Learn the 'small pad highway' pathing: driving over 3-4 small pads grants 48 boost without leaving defensive rotation."),
                ("How do I hit accurate power shots on net?", "Hit the ball immediately after it bounces off the ground (half-volley), striking it with the nose corner of your car while flipping directly through the ball's center mass."),
            ],
            "links": [
                ("Rocket League Official Esports & Patch Updates", "https://www.rocketleague.com/news/"),
                ("RLCS Championship Tour & VOD Analysis", "https://esports.rocketleague.com/"),
            ]
        },
        "elden-ring": {
            "genre": "rpg",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Poise & Stance Breaking Systems", "Every enemy and boss has an invisible Stance meter. Heavy attacks, jumping heavy attacks, and heavy Ashes of War deal heavy poise damage; breaking poise opens bosses to critical ripostes."),
                ("Invulnerability Frames (I-Frames) & Light Load", "Rolling grants 26 i-frames on medium load (under 70% weight) and 30 i-frames with extended distance on light load (under 30%). Over 70% induces heavy fat-rolling."),
                ("Buff Stacking Hierarchy", "You can stack 1 Body Buff (e.g. Flame Grant Me Strength, Black Flame Protection), 1 Aura Buff (Golden Vow), 1 Weapon Buff (Grease / Scholar's Armament), and multiple Unique Talisman Buffs simultaneously."),
                ("Jump Attack Dodging & Hitbox Evasion", "Jumping retracts the lower half of player hitboxes; low boss ground shockwaves (e.g. Godfrey stomp, Radagon hammer wave) can be jumped over while executing a free aerial heavy attack."),
            ],
            "maps": [
                ("Leyndell, Royal Capital", "Sprawling golden metropolis with multi-tiered rooftops, underground sewers, and grand avenues leading to the Erdtree sanctuary."),
                ("Caelid & Radahn's Festival", "Scarlet Rot wasteland housing sellia sorcery town, dragonbarrow high-damage region, and the Redmane Castle festival arena."),
                ("Stormveil Castle & Limgrave", "Intricate legacy dungeon with cliffside secret routes, ballista choke points, and rooftop nesting grounds for warhawks."),
            ],
            "tactics": [
                ("Boss Stagger Looping Strategy", "Pair colossal weapons or dual greatswords with the Claw Talisman and Raptor's Black Feathers armor. Alternate jumping heavy attacks to stagger bosses every 3-4 hits."),
                ("Status Effect Exploitation (Bleed / Frostbite)", "Hemorrhage (Bleed) deals 15% max HP percentage damage on proc; Frostbite deals 10% max HP damage and debuffs enemy defense by 20% for 30 seconds."),
            ],
            "controls": [
                ("Pouch Quick-Item Setup", "Assign healing Flask of Crimson Tears to Up-Pouch and Cerulean Flask to Down-Pouch; assign Torrent whistle to Left-Pouch. This frees your main item bar for consumables."),
                ("Target Lock Switching", "Flick right stick left or right to switch lock-on between boss head and limbs; lock off temporarily when fighting giant dragons to free camera movement around feet."),
            ],
            "qa": [
                ("How do I avoid Malenia's Waterfowl Dance attack?", "When she hovers in the air: sprint backward immediately to out-range wave 1; roll forward through wave 2; unlock camera and walk forward-right under wave 3."),
                ("What is the best way to level up attributes efficiently?", "Prioritize Vigor first (aim for 40 Vigor by mid-game, 60 Vigor by endgame). Weapon damage scaling primarily comes from weapon upgrade smithing stones early on, not raw stat points."),
            ],
            "links": [
                ("Bandai Namco Elden Ring Patch Notes", "https://en.bandainamcoent.eu/elden-ring/news"),
                ("Fextralife Elden Ring Complete Interactive Wiki", "https://eldenring.wiki.fextralife.com/"),
            ]
        },
        "god-of-war": {
            "genre": "story",
            "platforms": ["ps5", "pc"],
            "mechanics": [
                ("Shield Parry Counter & Realm Shift", "Tap L1 right before an enemy yellow-ring attack lands to execute a perfect shield parry; equipping the Talisman of Kvasir creates a Realm Shift that slows time for 3 seconds on last-second dodges."),
                ("Axe Frost vs Blade Burn Synergy", "Frost debuffs freeze enemy movement and amplify subsequent physical impacts; follow up with Blades of Chaos fire attacks to trigger Vaporize elemental bursts."),
                ("Runic Attack Cooldown Cycling", "Equip fast Light Runic attacks (e.g. Wrath of the Frost Ancient, Hel's Touch) for rapid interrupts and heavy Runic attacks for massive invulnerable crowd clearance."),
            ],
            "maps": [
                ("Realm of Midgard & Lake of Nine", "Expansive central hub connecting to ancient barrows, Valkyrie council seats, and dwarven smithies."),
                ("Alfheim (Light & Dark Elf Sanctuary)", "Ethereal realm featuring light crystal bridges, hive roots that require multi-target axe throws, and elven temple sanctums."),
                ("Niflheim & Muspelheim (Challenge Arenas)", "Deadly mist maze with survival timers and trial chambers testing endurance combat against high-tier Draugr and Valkyries."),
            ],
            "tactics": [
                ("Valkyrie Sigrun Mastery Loop", "Memorize unblockable red-ring attacks: roll immediately when she takes to the air for a diving scythe strike; throw the axe when she hovers for an aerial flash attack."),
                ("Stun Finisher Crowd Control", "Utilize bare-handed combat and Atreus light arrows to fill enemy stun meters rapidly, triggering cinematic instant-kill grabs that grant full invulnerability frames."),
            ],
            "controls": [
                ("Classic vs Default Keybinds", "Switch to Classic controls (Square/Triangle for light/heavy attacks) if preferred for traditional hack-and-slash feel, or keep R1/R2 for dedicated thumbstick camera aiming during throws."),
                ("Atreus Arrow Command Quick-Fire", "Tap Square repeatedly while attacking to direct Atreus to fire arrows into your targeted enemy, maintaining continuous stagger lock."),
            ],
            "qa": [
                ("How do I open Nornir Rune Chests with bells?", "Identify all 3 rune bells in the environment; position Kratos with a clear line of sight to all three; throw the axe in rapid succession so all three bells chime within 5 seconds."),
                ("What is the best armor set for endgame combat?", "The Valkyrie Armor set or Deadly Mist set from Niflheim offers the highest total stat spread, rapid cooldown reduction, and passive health regeneration."),
            ],
            "links": [
                ("PlayStation God of War Official Guide", "https://www.playstation.com/en-us/games/god-of-war/"),
            ]
        },
        "resident-evil-4": {
            "genre": "story",
            "platforms": ["ps5", "xbox", "pc"],
            "mechanics": [
                ("Combat Knife Durability & Parry Timings", "Combat knife can parry any physical strike including chainsaw blades, but drains durability. Repair knives at the Merchant and prioritize upgrading knife durability first."),
                ("Knee Stagger to Suplex / Melee Kick", "Shoot oncoming Ganados in the knee or head to trigger a momentary stagger animation, then sprint forward and press Action to perform a roundhouse kick or suplex that knocks down surrounding enemies."),
                ("Attache Case Spatial Inventory Optimization", "Rotate items with L1/R1 to pack herbs, ammo, and weapons tightly; buy case size expansions from the Merchant immediately upon entering new chapters."),
            ],
            "maps": [
                ("The Village (El Pueblo)", "Dense rural settlement featuring the iconic Village Square chainsaw ambush, Church graveyard, and lakeside cabin defense."),
                ("The Castle (Salazar's Domain)", "Massive gothic stronghold with hedge mazes, water rooms, Grand Hall catapults, and subterranean dungeons."),
                ("The Island (Military Complex)", "Heavily fortified base with Regenerador laboratory cryo-chambers, laser turret defenses, and industrial cargo yards."),
            ],
            "tactics": [
                ("Regenerador Biosensor Thermal Protocol", "Equip the Biosensor Thermal Scope on the stingray rifle to reveal parasite clusters inside Regeneradors' bodies; shoot each glowing parasite to destroy them without wasting dozens of shotgun shells."),
                ("Crowd Funneling & Flash Grenade Clear", "Funnel dense mobs through narrow doorways; throw a Flash Grenade when plagas sprout from enemies' necks to instantly kill all exposed parasites in a 10-meter radius."),
            ],
            "controls": [
                ("Laser Sight vs Reticle Settings", "Equip the Laser Sight accessory on compatible handguns (SG-09 R, Punisher) to remove weapon bloom entirely, ensuring 100% pinpoint accuracy even while moving."),
                ("Quick-Turn 180 Recovery", "Pull back on the movement stick and tap the sprint button to instantly rotate 180 degrees, allowing quick retreats when enemies flank your rear."),
            ],
            "qa": [
                ("How do I defeat the Chainsaw Sisters easily?", "Throw a heavy grenade into the doorway as they approach, followed by a flash grenade to trigger a melee prompt, and finish with shotgun blasts while they are grounded."),
                ("Which handgun is best to fully upgrade (Exclusive)?", "The default SG-09 R or Silver Ghost features a 5x critical hit rate exclusive upgrade, making 1 out of every 3 headshots an instant kill."),
            ],
            "links": [
                ("Capcom Resident Evil 4 Official Community", "https://www.residentevil.com/re4/"),
            ]
        },
        "the-last-of-us-2": {
            "genre": "story",
            "platforms": ["ps5"],
            "mechanics": [
                ("Prone Concealment & Grass Mechanics", "Going fully prone in tall grass drastically reduces enemy visual detection cones; watch the detection meter and crawl backward if a searcher steps too close."),
                ("Dodge Counter Window", "Press L1 right as an enemy melee weapon swings; Ellie will duck under the blow, granting a 1-second opening for a 3-hit knife counter-attack."),
                ("Scent Trails & Guard Dog Evasion", "Guard dogs trace Ellie's physical scent path; throw bottles or smoke bombs along your previous path to confuse the dog's acoustic and olfactory tracking."),
            ],
            "maps": [
                ("Downtown Seattle (Day 1 Open World)", "Sprawling flooded city center featuring the Courthouse, Bank vault shotgun, and music shop."),
                ("Hillcrest (Suburban Warfare)", "Multi-level residential streets with backyards, fence hops, and houses packed with WLF patrols and attack dogs."),
                ("The Hospital Basement (Ground Zero)", "Claustrophobic quarantine wing filled with stalking infected, culminative in the Rat King multi-phase boss encounter."),
            ],
            "tactics": [
                ("Human vs Infected Luring Protocol", "Throw bottles into rooms where WLF soldiers and Clickers are both present; the noise prompts Clickers to attack the human guards, wiping both factions without expending your ammo."),
                ("Trap Mine Ambush Setups", "Place explosive trap mines along narrow corridor corners behind you when being chased, completely eliminating pursuit squads."),
            ],
            "controls": [
                ("Accessibility Combat Customization", "Configure alternate button toggles for sprint and listen mode; enable high-contrast display mode for visibility during dense night encounters."),
                ("Fast Weapon Holster Switch", "Tap Left or Right on the D-Pad to swap instantly between long guns and sidearms without opening full weapon wheels."),
            ],
            "qa": [
                ("How do I kill Clickers silently without using shivs?", "Ellie possesses an unbreakable switchblade and can stealth-grab Clickers from behind by crouching and moving at the slowest possible speed."),
                ("How do I beat the Rat King boss safely?", "Keep sprinting around the circular medical pillars; use the flamethrower to deal damage over time while firing pipe bombs and hunting rifle rounds into its core."),
            ],
            "links": [
                ("Naughty Dog The Last of Us Part II Official", "https://www.naughtydog.com/"),
            ]
        },
        "cyberpunk": {
            "genre": "rpg",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Sandevistan Time Dilation & Reflexes", "Operating system cyberware that slows time up to 90%, allowing players to slice through entire squads with katanas before enemies fire a single shot."),
                ("Netrunning RAM Queue & Overclock", "Queue multiple quickhacks (Contagion + Overheat, Cyberware Malfunction + Short Circuit) on a single enemy; activate Overclock to expend health as additional RAM."),
                ("Air Dash & Double Jump Traversal", "Combine Reinforced Tendons (Double Jump) with the Reflexes Dash skill to execute mid-air dash loops across Night City rooftops at highway speeds."),
            ],
            "maps": [
                ("Night City Center & Corpo Plaza", "Towering corporate monoliths with tight security checkpoints, pedestrian skyways, and high-tier cyberware ripperdocs."),
                ("Dogtown (Phantom Liberty Combat Zone)", "Walled-off black-market enclave ruled by Barghest; features airdrop combat crates and high-stakes vehicle smuggling contracts."),
                ("Badlands & Pacifica", "Arid desert perimeter and derelict coastal ruins housing nomad camps, wind turbines, and Voodoo Boys data hubs."),
            ],
            "tactics": [
                ("Contagion + Burn Explosion Synergy", "Upload the Contagion quickhack to spread poison across a group; immediately ignite the poisoned enemies with thermal bullets or Overheat to trigger massive combustions."),
                ("Smart Weapon Tracking Protocol", "Equip Smart Link hand cyberware and smart SMGs; aim slightly above cover to allow micro-guided bullets to curve over barriers and strike enemy heads."),
            ],
            "controls": [
                ("Cyberware Hotkey Configuration", "Bind Sandevistan / Berserk / Overclock to a dedicated mouse thumb button or E+Q combo for instantaneous reflex activation in firefights."),
                ("Vehicle Handling Calibration", "Adjust steering sensitivity and camera follow distance in settings for smoother drift control in high-speed street races."),
            ],
            "qa": [
                ("What is the best way to earn money (Eurodollars) quickly?", "Complete NCPD Scanner Hustles and sell dropped tier 4 and tier 5 weapons at drop points rather than disassembling them early on."),
                ("How do I survive maximum 5-star police MaxTac encounters?", "Keep moving continuously using Air Dash; MaxTac officers possess heavy cyberware that resists single quickhacks; use EMP grenades to disable their Sandevistan."),
            ],
            "links": [
                ("CD Projekt Red Cyberpunk 2077 Patch Archive", "https://www.cyberpunk.net/en/news/"),
            ]
        },
        "red-dead": {
            "genre": "story",
            "platforms": ["pc", "ps5", "xbox"],
            "mechanics": [
                ("Dead Eye Manual Targeting & Lethal Shading", "Leveling Dead Eye allows manual tagging of targets with R1/RB; higher levels highlight vital organs (brain, heart) in red for guaranteed one-shot kills."),
                ("Horse Bonding & Drift Physics", "Reaching Level 4 horse bonding unlocks the horse drift (hold Square/X while moving) and rear-up, maximizing escape agility through thick forests."),
                ("Core Degradation & Temperature Management", "Health, Stamina, and Dead Eye cores drain faster in extreme cold or heat; wear climate-appropriate outfits stored on your horse saddle."),
            ],
            "maps": [
                ("Saint Denis (Industrial Frontier City)", "Bustling cobblestone metropolis with police patrols, trolley cars, theater houses, and underground fencing operations."),
                ("Valentine & The Heartlands", "Classic mud-soaked livestock town featuring the iconic saloon, gunsmith, and expansive open plains."),
                ("Colter & The Grizzlies", "Frozen snow-capped peaks in Ambarino, home to legendary white bison, wolves, and the Flaco Hernandez hideout."),
            ],
            "tactics": [
                ("Bounty Hunter Ambush Defense", "When lawmen or bounty hunters track you, dismount immediately and take high ground behind rocks; use the Rolling Block rifle to eliminate them before they close range."),
                ("Hunting Perfect Pelts (3-Star Protocol)", "Study animals through binoculars to verify 3-star status; use the Bow with Improved Arrows for big game or Varmint Rifle for small game, aiming strictly for headshots."),
            ],
            "controls": [
                ("First-Person vs Third-Person Controls", "Toggle first-person mode for fluid indoors looting and faster walk speeds inside buildings; third-person provides maximum spatial awareness on horseback."),
                ("Quick Weapon Holster Tap", "Double tap L1/LB to execute a stylish handgun spin holster flourish before returning sidearm to holster."),
            ],
            "qa": [
                ("How do I avoid losing honor during missions?", "Greet townspeople regularly; throw caught fish back into rivers; never loot innocent bystander corpses in public areas."),
                ("Where is the best horse in the game found for free?", "The White Arabian horse spawns along the western shore of Lake Isabella in Ambarino; approach slowly while calming it to mount and break it."),
            ],
            "links": [
                ("Rockstar Games Red Dead Redemption 2 Official", "https://www.rockstargames.com/reddeadredemption2"),
            ]
        },
        "starcraft": {
            "genre": "strategy",
            "platforms": ["pc"],
            "mechanics": [
                ("Macro Production Cycle & Worker Saturation", "Keep Town Halls producing workers continuously until reaching 66-70 workers (3 fully saturated bases: 16 on minerals, 6 on gas per base); avoid supply blocks by building pylons/depots/overlords ahead of cap."),
                ("Stutter-Step Kiting (Bio & Stalkers)", "Issue an attack-move command, wait for unit attack animation to fire, then immediately right-click backward, repeating the cycle to kite slower melee units indefinitely."),
                ("Creep Spread & Chronoboost Timings", "Zerg queens must connect tumor lines to provide 30% bonus movement speed across the map; Protoss chronoboosts must cycle between research upgrades and worker production."),
            ],
            "maps": [
                ("Alcyone & Post-Youth (Standard Ladder)", "Symmetrical competitive 2-player ladder maps featuring standard ramp naturals, destructible rock chokes, and clear third base expansion angles."),
                ("Equilibrium & Oceanborn", "Expansive macro maps with wide open center corridors, favoring high-mobility ling-bane or blink stalker harass before committing to base sieges."),
            ],
            "tactics": [
                ("Terran Bio-Mine vs Zerg Ling-Bane", "Pre-split marine squads into concave semicircles before engaging; burrow widow mines along retreat paths to detonate chasing baneling packs."),
                ("Protoss Warp Prism Harassment", "Fly a Warp Prism into the rear of enemy main base; warp in 4 zealots or high templar to storm worker lines while attacking the natural expansion simultaneously."),
            ],
            "controls": [
                ("Camera Location Hotkeys Setup", "Bind Camera Hotkeys (F1-F5) to Base 1, Base 2, Base 3, Base 4, and Rally point; this allows instantaneous base management without touching the minimap."),
                ("Rapid Fire Keybind Configuration", "Configure hotkeys in SC2 settings to enable Rapid Fire on abilities like Ravager Corrosive Bile or High Templar Storm for instant multi-cast."),
            ],
            "qa": [
                ("How do I defend early Zergling or Zealot rushes?", "Wall off your natural choke with Supply Depots / Gateways; keep a repair SCV ready or hold the wall gap with a Zealot on Hold Position."),
                ("What does 'APM' mean and how much do I need?", "Actions Per Minute (APM) measures input speed. Competitive Grandmasters average 250-350 APM, but clean decision-making and macro cycles matter far more than spam clicks."),
            ],
            "links": [
                ("StarCraft II Official Balance Updates", "https://news.blizzard.com/en-us/starcraft2"),
            ]
        },
        "genshin": {
            "genre": "rpg",
            "platforms": ["pc", "ps5", "ios", "android"],
            "mechanics": [
                ("Elemental Reaction Gauge Theory", "Elements apply units of aura (1U, 2U). Triggering reactions consumes gauge: Forward reactions (Hydro on Pyro for Vaporize, Pyro on Cryo for Melt) consume 2x gauge; Reverse reactions consume 0.5x gauge."),
                ("Internal Cooldown (ICD) & Three-Hit Rule", "Standard ICD applies elemental status once every 2.5 seconds or once every 3 normal attacks; characters with zero ICD (e.g. Xiangling burst) trigger reactions on every single hit."),
                ("Energy Recharge & Battery Particle Funneling", "Generate elemental particles with a battery support (e.g. Bennett, Favonius weapons), then immediately switch to your main DPS character to catch the particles, maximizing energy gain."),
            ],
            "maps": [
                ("Mondstadt & Dragonspine Peak", "Windy plains, the city of freedom, and the sub-zero freezing mountain peak testing Sheer Cold survival mechanics."),
                ("Liyue Harbor & The Chasm", "Harbor of contracts with towering geo cliffs, stone forests, and the mysterious subterranean Chasm mining shafts."),
                ("Inazuma, Sumeru & Fontaine", "Electro islands with thunder barriers, rainforest and desert biomes with dendro grapples, and Fontaine underwater diving zones."),
            ],
            "tactics": [
                ("National Team Rotation Loop", "Bennett Burst -> Xiangling Burst & Skill -> Xingqiu Burst & Skill -> on-field driver normal attacks; triggers continuous Vaporize damage every second."),
                ("Hyperbloom Floral Core Trigger", "Apply Hydro and Dendro to produce Dendro Cores on the ground; hit cores with high Elemental Mastery Electro attacks (Kuki Shinobu, Raiden) to launch homing Hyperbloom missiles."),
            ],
            "controls": [
                ("Party Switching Shortcuts", "On PC, press Alt + 1/2/3/4 to instantly switch character and cast their Elemental Burst in a single input."),
                ("Dragonstrike Plunge Technique", "Hit an enemy shield or heavy hitbox to induce hitlag, jump immediately, and dash-plunge for free high-damage plunging attacks with claymore characters."),
            ],
            "qa": [
                ("What artifacts should I prioritize farming first?", "The Emblem of Severed Fate domain in Inazuma is the most resin-efficient domain, providing optimal 4-piece sets for sub-DPS supports (Xiangling, Xingqiu, Yelan, Raiden)."),
                ("What is the difference between ATK% and Elemental DMG Bonus?", "Elemental DMG Bonus calculates as a multiplier on total damage at the end of the formula, making an Elemental DMG goblet almost universally superior to an ATK% goblet."),
            ],
            "links": [
                ("HoYoverse Genshin Impact Official", "https://genshin.hoyoverse.com/"),
            ]
        },
    }

    now_iso = "2026-11-28T12:00:00Z"

    for gid, data in catalog_deep_data.items():
        genre = data["genre"]
        platforms = data["platforms"]

        # Mechanics / Glitches
        for title, body in data.get("mechanics", []):
            records.append({
                "game_id": gid,
                "genre": genre,
                "platforms": platforms,
                "layer": "mechanic",
                "title": title,
                "body": body,
                "source": "canonical_aigameria_engine",
                "url": "",
                "updated_at": now_iso,
            })

        # Maps
        for title, body in data.get("maps", []):
            records.append({
                "game_id": gid,
                "genre": genre,
                "platforms": platforms,
                "layer": "maps",
                "title": title,
                "body": body,
                "source": "canonical_aigameria_engine",
                "url": "",
                "updated_at": now_iso,
            })

        # Tactics
        for title, body in data.get("tactics", []):
            records.append({
                "game_id": gid,
                "genre": genre,
                "platforms": platforms,
                "layer": "tactics",
                "title": title,
                "body": body,
                "source": "canonical_aigameria_engine",
                "url": "",
                "updated_at": now_iso,
            })

        # Controls
        for title, body in data.get("controls", []):
            records.append({
                "game_id": gid,
                "genre": genre,
                "platforms": platforms,
                "layer": "controls",
                "title": title,
                "body": body,
                "source": "canonical_aigameria_engine",
                "url": "",
                "updated_at": now_iso,
            })

        # QA
        for title, body in data.get("qa", []):
            records.append({
                "game_id": gid,
                "genre": genre,
                "platforms": platforms,
                "layer": "qa",
                "title": title,
                "body": body,
                "source": "canonical_aigameria_engine",
                "url": "",
                "updated_at": now_iso,
            })

        # Links
        for title, url in data.get("links", []):
            records.append({
                "game_id": gid,
                "genre": genre,
                "platforms": platforms,
                "layer": "links",
                "title": title,
                "body": f"Official verified reference link and meta resource for {gid.upper()}: {title}",
                "source": "canonical_aigameria_engine",
                "url": url,
                "updated_at": now_iso,
            })

    return records


def main():
    print("=== AIGAMERIA MASS GAME DATA PACK GENERATOR ===")

    # 1. Gather all components
    payload: list[dict] = []
    payload.extend(NEW_CATALOG_GAMES)

    buttons = build_button_actions()
    print(f"Generated button actions: {len(buttons)}")
    payload.extend(buttons)

    records = build_multi_layer_records()
    print(f"Generated multi-layer records: {len(records)}")
    payload.extend(records)

    # 2. Strict Isolation Audit
    print("Verifying football isolation across non-football entries...")
    violations = 0
    for idx, item in enumerate(payload):
        gid = item.get("game_id", "")
        if not isolation.is_football_game(gid):
            blob = f"{item.get('title','')} {item.get('body','')} {item.get('normal_action_en','')} {item.get('trial_behavior_en','')}"
            match = FOOTBALL_MARKER_RX.search(blob)
            if match:
                print(f"ERROR: Football violation in non-football game '{gid}' record {idx}: '{match.group(0)}'")
                violations += 1

    if violations > 0:
        print(f"FATAL: {violations} football isolation violations detected! Aborting.")
        sys.exit(1)
    print("Football isolation check passed: 0 violations.")

    # 3. Write structured pack to ingest directory
    out_file = BACKEND_DIR / "ingest" / "canonical_mass_game_pack.json"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {len(payload)} total records to: {out_file}")

    # 4. Ingest and normalize via ingest_pipeline
    print("Executing automated raw archiving and database normalization...")
    from app import ingest_pipeline
    res = ingest_pipeline.ingest_and_normalize_pack(str(out_file), source_label="canonical_mass_game_pack")
    print(f"Ingest Result: {res}")


if __name__ == "__main__":
    main()
