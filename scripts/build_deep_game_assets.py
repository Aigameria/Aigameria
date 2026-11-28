#!/usr/bin/env python3
"""Build deep granular button mappings and expanded datasets for FIFA, GTA-V, and major titles.

Generates:
1. backend-aigameria/ingest/canonical_button_mappings.json:
   Detailed per-button mappings and trainer trial behaviors across PS5, Xbox, and PC for all catalog games.
2. backend-aigameria/ingest/canonical_deep_expansions.json:
   Massive expansion for standard FIFA, GTA-V, and key games covering:
   - maps/locations (Fort Zancudo, Cayo Perico, Diamond Casino, Pitch Zones, etc.)
   - tricks, mechanics & tactics (cancel combos, speed boosts, market cycles)
   - Q&A and official reference links.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INGEST_DIR = ROOT / "backend-aigameria" / "ingest"
INGEST_DIR.mkdir(parents=True, exist_ok=True)

FOOTBALL_GAMES = {"fc27", "efootball", "fifa"}
FOOTBALL_MARKERS = [
    "4-3-3", "4-2-3-1", "real madrid", "mbapp", "vinicius", "bellingham",
    "haland", "haaland", "fullback", "winger", "striker", "penalty box",
    "dribl", "header", "finesse", "goalkeeper", "midfield", "sbc", "fut ",
    "ultimateteam", "ultimate team"
]

def check_isolation(records: list[dict]):
    for item in records:
        gid = item.get("game_id", "")
        if gid not in FOOTBALL_GAMES:
            blob = f"{item.get('title','')} {item.get('body','')} {item.get('normal_action_en','')} {item.get('trial_behavior_en','')} {item.get('combo_context_en','')}".lower()
            for marker in FOOTBALL_MARKERS:
                if marker in blob:
                    raise ValueError(f"ISOLATION BREACH in game '{gid}': found '{marker}' in '{item.get('title') or item.get('label_en')}'")


def get_button_actions() -> list[dict]:
    buttons = []

    # ==========================================
    # 1. FIFA & FC 27 (Sports - Football)
    # ==========================================
    for gid in ("fifa", "fc27"):
        buttons.extend([
            {
                "game_id": gid, "button_id": "cross", "platform": "ps5",
                "label_en": "Ground Pass / Contain", "label_fa": "پاس زمینی / مهار",
                "normal_action_en": "Delivers direct grounded pass to feet; in defense holds jockey contain.",
                "normal_action_fa": "پاس زمینی مستقیم؛ در دفاع مهار حریف.",
                "trial_behavior_en": "Evaluates pass accuracy and release angle within 220ms window.",
                "trial_behavior_fa": "سنجش دقت پاس و زاویه ارسال در پنجره ۲۲۰ میلی‌ثانیه‌ای.",
                "combo_context_en": "Tap L1 + Cross for 1-2 give-and-go pass with forward sprint trigger.",
                "timing_ms": 220
            },
            {
                "game_id": "fifa", "button_id": "a", "platform": "xbox",
                "label_en": "Ground Pass / Contain", "label_fa": "پاس زمینی / مهار",
                "normal_action_en": "Ground pass to closest teammate; defensive contain.",
                "trial_behavior_en": "Release pass under pressure within 200ms of tackle proximity.",
                "combo_context_en": "Hold LB + A to trigger 1-2 pass return sprint.",
                "timing_ms": 200
            },
            {
                "game_id": gid, "button_id": "circle", "platform": "ps5",
                "label_en": "Shoot / Standing Tackle", "label_fa": "شوت / تکل ایستاده",
                "normal_action_en": "Charges shot power gauge on attack; executes standing tackle on defense.",
                "normal_action_fa": "شارژ قدرت شوت؛ تکل ایستاده در دفاع.",
                "trial_behavior_en": "Green-timed finishing challenge: tap second time right at ball contact.",
                "trial_behavior_fa": "چالش شوت زمان‌بندی سبز: تپ مجدد در لحظه برخورد پا با توپ.",
                "combo_context_en": "Hold L1 + Circle for chip shot over rushing goalkeeper.",
                "timing_ms": 250
            },
            {
                "game_id": gid, "button_id": "square", "platform": "ps5",
                "label_en": "Lob Pass / Slide Tackle", "label_fa": "پاس هوایی / تکل لغزنده",
                "normal_action_en": "Lofted aerial cross or clearance; executes sliding challenge on defense.",
                "normal_action_fa": "ارسال سانتر هوایی؛ تکل خشن لغزنده در دفاع.",
                "trial_behavior_en": "Measures crossing height and box placement timing.",
                "trial_behavior_fa": "سنجش ارتفاع سانتر و دقت فرود در محوطه جریمه.",
                "combo_context_en": "Hold L1 + Square for early whipped cross into the corridor of uncertainty.",
                "timing_ms": 240
            },
            {
                "game_id": gid, "button_id": "triangle", "platform": "ps5",
                "label_en": "Through Ball / Goalkeeper Rush", "label_fa": "پاس در عمق / خروج دروازه‌بان",
                "normal_action_en": "Threaded pass into open space ahead of runner; commands keeper off line.",
                "normal_action_fa": "ارسال پاس در عمق جلو پای بازیکن؛ خروج دروازه‌بان.",
                "trial_behavior_en": "Tests weight of pass matching the acceleration curve of attacker.",
                "trial_behavior_fa": "سنجش وزن و شتاب پاس متناسب با سرعت مهاجم.",
                "combo_context_en": "Hold L1 + Triangle for lofted through ball over center-backs.",
                "timing_ms": 230
            },
            {
                "game_id": gid, "button_id": "r1", "platform": "ps5",
                "label_en": "Controlled Sprint / Second Man Press", "label_fa": "دویدن کنترلی / پرس یار دوم",
                "normal_action_en": "High-agility close control dribble; calls AI teammate to pressure ball carrier.",
                "normal_action_fa": "حمل توپ با گام‌های ریز و چابک؛ احضار یار دوم برای پرس.",
                "trial_behavior_en": "Tests tight space navigation through slalom obstacle cones.",
                "trial_behavior_fa": "آزمون عبور از موانع مخروطی با لمس‌های کوتاه توپ.",
                "combo_context_en": "Hold R1 + Circle for precision finesse curl shot into upper 90.",
                "timing_ms": 210
            },
            {
                "game_id": gid, "button_id": "l2", "platform": "ps5",
                "label_en": "Shield Ball / Jockey Defense", "label_fa": "محافظت از توپ / دفاع جاگیری",
                "normal_action_en": "Puts physical body between opponent and ball; defensive jockey stance.",
                "normal_action_fa": "حفاظت از توپ با بدن؛ جاگیری و حفظ فاصله دفاعی.",
                "trial_behavior_en": "Tests defensive lane interception reaction time without overcommitting.",
                "trial_behavior_fa": "سنجش زمان عکس‌العمل برای قطع مسیر پاس بدون خروج از تعادل.",
                "combo_context_en": "Hold L2 + R2 for fast running jockey along lateral wingers.",
                "timing_ms": 190
            }
        ])

    # ==========================================
    # 2. GTA V (Sandbox - Story)
    # ==========================================
    buttons.extend([
        {
            "game_id": "gta-v", "button_id": "cross", "platform": "ps5",
            "label_en": "Sprint / Accelerate / Climb", "label_fa": "دویدن سریع / گاز دادن / بالا رفتن",
            "normal_action_en": "Tap repeatedly for full sprint; climb ledges and fences.",
            "normal_action_fa": "تپ مکرر برای دویدن با سرعت حداکثر؛ بالا رفتن از لبه‌ها.",
            "trial_behavior_en": "Sprint cadence trainer: rhythm tap at 180bpm without burning full stamina.",
            "trial_behavior_fa": "تمرین ریتم دویدن ۱۸۰ تپ در دقیقه برای جلوگیری از اتمام استقامت.",
            "combo_context_en": "While aiming (L2), press Cross while tilting stick to execute combat roll.",
            "timing_ms": 180
        },
        {
            "game_id": "gta-v", "button_id": "a", "platform": "xbox",
            "label_en": "Sprint / Climb / Roll", "label_fa": "دویدن / بالا رفتن / رول",
            "normal_action_en": "Rapid sprint and vault over barriers.",
            "trial_behavior_en": "Combat obstacle course: vault, roll, and sprint timing.",
            "combo_context_en": "Aim (LT) + Direction + A triggers evasive roll.",
            "timing_ms": 180
        },
        {
            "game_id": "gta-v", "button_id": "r2", "platform": "ps5",
            "label_en": "Fire Weapon / Vehicle Accelerate", "label_fa": "شلیک / گاز ماشین",
            "normal_action_en": "Discharges active firearm; full throttle vehicle throttle.",
            "normal_action_fa": "شلیک سلاح فعال؛ گاز دادن به خودرو تا حداکثر سرعت.",
            "trial_behavior_en": "Reaction time trigger: fire instant headshot upon visual pop-up target.",
            "trial_behavior_fa": "سنجش سرعت واکنش: شلیک فوری به سر هدف ناگهانی.",
            "combo_context_en": "Drive-by: hold L1 to aim sidearm, press R2 to fire through car window.",
            "timing_ms": 150
        },
        {
            "game_id": "gta-v", "button_id": "l2", "platform": "ps5",
            "label_en": "Aim Down Sight / Vehicle Reverse", "label_fa": "نشانه‌گیری / دنده عقب",
            "normal_action_en": "Enters precision targeting lock; vehicle brake and reverse.",
            "normal_action_fa": "ورود به حالت هدف‌گیری قفل‌شونده؛ ترمز و دنده عقب خودرو.",
            "trial_behavior_en": "Snap-aim calibration: snap reticle from target to target within 200ms.",
            "trial_behavior_fa": "کالیبراسیون قفل هدف: سوئیچ سریع روی اهداف متعدد در ۲۰۰ میلی‌ثانیه.",
            "combo_context_en": "Hold L2 + click L3+R3 for Michael bullet-time slow motion.",
            "timing_ms": 200
        },
        {
            "game_id": "gta-v", "button_id": "square", "platform": "ps5",
            "label_en": "Jump / Dive / Handbrake", "label_fa": "پرش / دایو / ترمز دستی",
            "normal_action_en": "Leaps forward; vehicle handbrake for sharp drifting turns.",
            "normal_action_fa": "پرش به جلو؛ ترمز دستی برای پیچیدن و دریفت تند.",
            "trial_behavior_en": "Drift line trial: initiate 90-degree corner slide at 80mph.",
            "trial_behavior_fa": "آزمون پیچ ۹۰ درجه با ترمز دستی در سرعت بالا بدون تصادف.",
            "combo_context_en": "Sprint (Cross) + Jump (Square) triggers forward ragdoll dive.",
            "timing_ms": 190
        },
        {
            "game_id": "gta-v", "button_id": "r1", "platform": "ps5",
            "label_en": "Take Cover", "label_fa": "سنگر گرفتن",
            "normal_action_en": "Snaps against walls, barriers, and low vehicle panels for cover.",
            "normal_action_fa": "چسبیدن به دیوارها، ستون‌ها و بدنه ماشین‌ها برای سنگرگیری.",
            "trial_behavior_en": "Cover transition test: swap between adjacent pillars without taking fire.",
            "trial_behavior_fa": "جابه‌جایی سریع بین دو سنگر بدون اصابت گلوله.",
            "combo_context_en": "While in cover, press R2 without aiming for blind-fire suppression.",
            "timing_ms": 170
        },
        {
            "game_id": "gta-v", "button_id": "l3_r3", "platform": "ps5",
            "label_en": "Special Ability Trigger", "label_fa": "فعال‌سازی توانایی ویژه",
            "normal_action_en": "Franklin driving slow-mo, Michael marksman focus, Trevor rampage.",
            "normal_action_fa": "اسلوموشن رانندگی فرانکلین، تمرکز تیراندازی مایکل، حالت خشم ترور.",
            "trial_behavior_en": "Special gauge management: maximize duration across high-speed obstacles.",
            "trial_behavior_fa": "مدیریت نوار انرژی توانایی در عبور از ترافیک سنگین بدون آسیب.",
            "combo_context_en": "Trigger during high-speed police spikes to steer precisely between gaps.",
            "timing_ms": 160
        }
    ])

    # ==========================================
    # 3. CS2 & VALORANT & SHOOTERS
    # ==========================================
    buttons.extend([
        {
            "game_id": "cs2", "button_id": "mouse1", "platform": "pc",
            "label_en": "Primary Fire / Spray", "label_fa": "شلیک اصلی / رگبار",
            "normal_action_en": "Fires equipped weapon; holding down discharges full automatic spray.",
            "trial_behavior_en": "Spray pattern compensation trainer: pull mouse matching inverted recoil curve.",
            "combo_context_en": "Counter-strafe (D->A) then instant Mouse1 for 100% first-bullet accuracy.",
            "timing_ms": 160
        },
        {
            "game_id": "cs2", "button_id": "mouse2", "platform": "pc",
            "label_en": "Secondary Fire / Scope Zoom", "label_fa": "شلیک ثانویه / زوم اسکوپ",
            "normal_action_en": "Zooms AWP/Scout optic; removes silencer; toggles burst mode.",
            "trial_behavior_en": "Quickscope flick test: zoom and fire within 150ms on moving target.",
            "combo_context_en": "AWP shot -> quick double Q swap to reset bolt animation.",
            "timing_ms": 150
        },
        {
            "game_id": "cs2", "button_id": "space", "platform": "pc",
            "label_en": "Jump / Bunnyhop", "label_fa": "پرش / بانی‌هاپ",
            "normal_action_en": "Vertical jump; clears boxes and obstacles.",
            "trial_behavior_en": "Sub-tick jump timing: synchronize jump keypress with scroll wheel.",
            "combo_context_en": "Jump-Throw utility bind (Jump + -attack) for consistent site smokes.",
            "timing_ms": 170
        },
        {
            "game_id": "valorant", "button_id": "e", "platform": "pc",
            "label_en": "Signature Ability", "label_fa": "قابلیت امضا",
            "normal_action_en": "Casts agent signature power (Jett dash, Sova recon, Reyna dismiss).",
            "trial_behavior_en": "Emergency reaction cast: activate defensive escape within 120ms of flash cue.",
            "combo_context_en": "Directional key (A/D/S) + E triggers instant directional Tailwind.",
            "timing_ms": 120
        },
        {
            "game_id": "valorant", "button_id": "c", "platform": "pc",
            "label_en": "Basic Ability 1 / Smoke / Heal", "label_fa": "قابلیت پایه ۱",
            "normal_action_en": "Deploys support utility (Cloudburst, Shock Dart, Boom Bot).",
            "trial_behavior_en": "Lineup execution: aim crosshair at map geometry landmark and release.",
            "combo_context_en": "Cast Cloudburst (C) then curve projectile using mouse sweep.",
            "timing_ms": 190
        },
        {
            "game_id": "warzone", "button_id": "r3", "platform": "ps5",
            "label_en": "Slide / Crouch / Prone", "label_fa": "اسلاید / نشستن / درازکش",
            "normal_action_en": "Tactical layout slide; drops stance behind barricades.",
            "trial_behavior_en": "Slide-cancel timing: double-tap crouch then jump within 200ms.",
            "combo_context_en": "Tac-sprint -> Slide (R3) -> Slide (R3) -> Jump (X) to reset sprint.",
            "timing_ms": 200
        },
        {
            "game_id": "apex", "button_id": "l1", "platform": "ps5",
            "label_en": "Tactical Ability", "label_fa": "قابلیت تاکتیکال",
            "normal_action_en": "Deploys character tactical (Wraith Phase, Horizon Grav Lift, Pathfinder Hook).",
            "trial_behavior_en": "Grapple slingshot test: attach hook at 45-degree angle and jump at impact.",
            "combo_context_en": "Grapple -> jump apex -> air strafe right for 80-meter jump.",
            "timing_ms": 170
        }
    ])

    # ==========================================
    # 4. NBA 2K & ROCKET LEAGUE (Sports non-football)
    # ==========================================
    buttons.extend([
        {
            "game_id": "nba2k", "button_id": "square", "platform": "ps5",
            "label_en": "Shoot / Steal", "label_fa": "شوت / دزدی توپ",
            "normal_action_en": "Jump shot release button; attempts swipe steal on defense.",
            "trial_behavior_en": "Shot meter green window challenge: release at top of jumper apex.",
            "combo_context_en": "Double tap Square while driving for spinning layup / gather.",
            "timing_ms": 220
        },
        {
            "game_id": "nba2k", "button_id": "r2", "platform": "ps5",
            "label_en": "Turbo / Sprint", "label_fa": "توربو / دویدن پرسرعت",
            "normal_action_en": "Accelerates player speed; enables contact dunk animations.",
            "trial_behavior_en": "Stamina conservation test: burst turbo only on blow-by drives.",
            "combo_context_en": "Hold R2 + flick Right Stick down for momentum step-back jumper.",
            "timing_ms": 180
        },
        {
            "game_id": "rocket-league", "button_id": "cross", "platform": "ps5",
            "label_en": "Jump / Dodge / Flip", "label_fa": "پرش / فلیپ / دوج",
            "normal_action_en": "Lifts car off ground; second tap executes directional flip.",
            "trial_behavior_en": "Double-jump aerial test: launch to ceiling height in under 1.2s.",
            "combo_context_en": "Hold jump + tilt car back + release + jump again while boosting.",
            "timing_ms": 190
        },
        {
            "game_id": "rocket-league", "button_id": "circle", "platform": "ps5",
            "label_en": "Rocket Boost", "label_fa": "بوست راکت",
            "normal_action_en": "Expends rocket fuel for high acceleration and supersonic flight.",
            "trial_behavior_en": "Feather boost trial: maintain level hovering flight at crossbar height.",
            "combo_context_en": "Feather boost while air-rolling to make clean backboard clearances.",
            "timing_ms": 160
        }
    ])

    # ==========================================
    # 5. ELDEN RING & CYBERPUNK & STORY RPG
    # ==========================================
    buttons.extend([
        {
            "game_id": "elden-ring", "button_id": "l2", "platform": "ps5",
            "label_en": "Skill / Ash of War / Parry", "label_fa": "مهارت اسلحه / پری",
            "normal_action_en": "Activates equipped weapon Ash of War or shield parry.",
            "trial_behavior_en": "Parry timing frame window: deflect attack exactly on frames 4-10.",
            "combo_context_en": "Parry stance break -> step forward -> R1 for critical riposte.",
            "timing_ms": 180
        },
        {
            "game_id": "elden-ring", "button_id": "r2", "platform": "ps5",
            "label_en": "Heavy Attack / Charged Strike", "label_fa": "حمله سنگین / شارژی",
            "normal_action_en": "Delivers high-poise damage heavy attack; hold to charge fully.",
            "trial_behavior_en": "Stance break gauge tester: land 3 consecutive fully-charged R2s.",
            "combo_context_en": "Jump (Cross) + Heavy Attack (R2) for high poise damage jump attack.",
            "timing_ms": 240
        },
        {
            "game_id": "cyberpunk", "button_id": "circle", "platform": "ps5",
            "label_en": "Crouch / Dodge / Air Dash", "label_fa": "نشستن / جاخالی / ایردش",
            "normal_action_en": "Duck into cover; tap mid-air with Reflexes perk to execute Air Dash.",
            "trial_behavior_en": "Air mobility chain test: jump, air dash, and bunnyhop on landing.",
            "combo_context_en": "Double tap Circle while holding W to dash forward into katana slice.",
            "timing_ms": 170
        },
        {
            "game_id": "red-dead", "button_id": "r3", "platform": "ps5",
            "label_en": "Dead Eye / Eagle Eye", "label_fa": "ددآی / ایگل‌آی",
            "normal_action_en": "Clicks right stick while aiming to slow time and tag lethal hitboxes.",
            "trial_behavior_en": "Dead eye multi-tag speed trial: paint 4 vital head tags within 1.5s.",
            "combo_context_en": "Draw weapon (L2) -> click R3 (Dead Eye) -> tag (R1) -> fire (R2).",
            "timing_ms": 200
        }
    ])

    check_isolation(buttons)
    return buttons


def get_deep_expansions() -> list[dict]:
    expansions = []

    # ==========================================
    # 1. DEEP EXPANSIONS FOR STANDARD FIFA
    # ==========================================
    fifa_exp = [
        # Tactics
        {
            "game_id": "fifa", "layer": "tactics",
            "title": "4-2-2-2 Box Overload Attack Formation",
            "body": "The 4-2-2-2 setup provides dual defensive pivots and twin CAMs. Set CAMs to 'Free Roam' and fullbacks to 'Stay Back While Attacking'. Creates dynamic 4v3 counter-attacking overloads in the attacking third.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "fifa", "layer": "tactics",
            "title": "Corner Kick Near-Post Header Routine",
            "body": "Select corner taker with high curve stat. Call second man to drag one defender out of the six-yard box, charge cross to 3.2 bars aiming at front edge of the penalty box, and jump for a driving near-post header.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "fifa", "layer": "tactics",
            "title": "Manual Goalkeeper Movement (R3) against Finesse",
            "body": "Click and hold R3 (Right Stick) to manually move the goalkeeper toward the far post when an opponent winds up for a curler outside the box. Shuts down 90% of long-range finesse shots.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        # Maps / Pitch
        {
            "game_id": "fifa", "layer": "maps",
            "title": "Six-Yard Box and Cutback Delivery Angles",
            "body": "The space between the six-yard box line and penalty spot is the prime scoring zone. Driven ground crosses (R1 + Ground Pass) delivered from within 10 yards of the byline bypass goalkeeper reach automatically.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "fifa", "layer": "maps",
            "title": "Midfield Third Pocket Navigation (Zone 14)",
            "body": "Zone 14 is the central area right outside the opponent penalty arc. Stationing a playmaker here allows instant through balls to wide wingers or low driven strikes past rushing center-backs.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        # Glitch / Tricks
        {
            "game_id": "fifa", "layer": "glitch",
            "title": "Elastico and Reverse Elastico Animation Cancel",
            "body": "Perform an Elastico (Right stick rotate 180 degrees clockwise), then tap L2 + R2 halfway through the skill to cancel into an immediate standing sprint burst, freezing opposing defenders in place.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "fifa", "layer": "glitch",
            "title": "Speed-Boost Step-Over Acceleration",
            "body": "Flick Right Stick forward and then 45 degrees left or right to perform a step-over, then immediately hold R2 Sprint. The player accelerates 25% faster than a normal sprint start from standstill.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        # QA
        {
            "game_id": "fifa", "layer": "qa",
            "title": "What are the best individual instructions for central midfielders?",
            "body": "For defensive midfielders, set Defensive Support to 'Stay Back While Attacking' and Defensive Position to 'Cover Center'. For box-to-box midfielders, set Support on Crosses to 'Get Into The Box'.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "fifa", "layer": "qa",
            "title": "How does chemistry affect Ultimate Team player attribute boosts?",
            "body": "3 Chemistry points maximize chemistry style stat increases (e.g. Hunter style grants +8 Pace and +6 Shooting). Players on 0 chemistry play with base face stats with zero penalties.",
            "url": "https://ea.com/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        },
        # Links
        {
            "game_id": "fifa", "layer": "links",
            "title": "EA FIFA Official Pitch Notes Archive",
            "body": "Historical and competitive tuning updates, gameplay patch notes, and esports rules from EA SPORTS.",
            "url": "https://www.ea.com/games/fifa", "genre": "sports", "platforms": ["pc", "ps5", "xbox"]
        }
    ]
    expansions.extend(fifa_exp)

    # ==========================================
    # 2. DEEP EXPANSIONS FOR GTA V
    # ==========================================
    gtav_exp = [
        # Tactics
        {
            "game_id": "gta-v", "layer": "tactics",
            "title": "Cayo Perico Solo Infiltration Drainage Pipe Route",
            "body": "Choose Kosatka submarine approach and Drainage Tunnel infiltration point. Equip Cutting Torch and Conspirators weapon loadout. Infiltrate El Rubio compound, loot primary objective, and swim south off the cliff to escape in under 11 minutes for Elite Challenge.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "tactics",
            "title": "Lester Stock Market Assassination Portfolio Schedule",
            "body": "Hotel Assassination: Betta Pharmaceuticals (sell at +80%). Multi-Target: Debonaire (sell at +80%, then invest in Redwood and sell at +300%). Vice: Fruit (sell at +50%). Bus: Vapid (buy after drop, sell at +100%). Invest all $30M from final heist to hit $2.1B max cash.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "tactics",
            "title": "CEO Vehicle Cargo Top Range Sourcing Trick",
            "body": "Store 10 standard range and 10 mid range vehicles in your vehicle warehouse without selling them. The game algorithm will then guarantee 100% top range sports car sourcing missions (T20, Osiris, Reaper) for maximum $80K export profit per car.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        # Maps / Locations
        {
            "game_id": "gta-v", "layer": "maps",
            "title": "Fort Zancudo Military Airbase Layout & Jet Hangars",
            "body": "Fort Zancudo is located on the western coast of San Andreas. Enter via the northern cliff jump or south gate. The P-996 Lazer jet sits inside the primary open hangar adjacent to the runway control tower.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "maps",
            "title": "Diamond Casino and Resort Vault Floorplan",
            "body": "Located off Vinewood Park Drive. Access points include Staff Lobby, Waste Disposal, and Roof Helipad. Maintenance staff disguise allows zero-heat transit to the lower security vault level.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "maps",
            "title": "Mount Chiliad Mural & Peak Cable Car Station",
            "body": "The tallest peak in San Andreas. The cable car station at the summit houses the famous Chiliad UFO mural. At 3:00 AM during stormy weather, a holographic UFO appears directly above the wooden viewing platform.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "maps",
            "title": "Cayo Perico Island Compound & Airfield Loot Sheds",
            "body": "Secondary loot targets (cocaine, gold, paintings) spawn across the North Dock, Main Dock, and Airport hangars. Scope the airfield lockup cameras during prep to plan optimal solo bag filling.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        # Glitch / Tricks
        {
            "game_id": "gta-v", "layer": "glitch",
            "title": "Combat Roll Reticle Reset Cancel",
            "body": "While aiming down sights, tapping jump + direction rolls your character and breaks enemy auto-aim locks on controller. Tapping swap weapon immediately at roll conclusion resets first-shot accuracy.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "glitch",
            "title": "Subway Tunnel 5-Star Police Evasion Route",
            "body": "Drive directly into the subterranean subway tunnel entrance near the Los Santos Storm Drain. Police AI cannot path underground, allowing a 5-star wanted level to dissipate safely within 60 seconds.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        # QA
        {
            "game_id": "gta-v", "layer": "qa",
            "title": "What is the fastest land vehicle in GTA Online?",
            "body": "The BF Weevil Custom with HSW (Hao's Special Works) performance upgrades reaches a top speed of 137.5 mph, making it the fastest land car in straight-line acceleration.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "gta-v", "layer": "qa",
            "title": "How to unlock the Packie McReary gunman for heists in GTA V?",
            "body": "Encounter the random event outside the Dollar Pills pharmacy in Strawberry. Help Packie and his accomplice escape police in a getaway car to recruit him as a high-skill, low-cut heist crew member.",
            "url": "https://rockstargames.com/V", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        },
        # Links
        {
            "game_id": "gta-v", "layer": "links",
            "title": "Rockstar Games Social Club & Heist Hub",
            "body": "Official Rockstar Games community tracker, crew leaderboards, and weekly GTA Online bonuses.",
            "url": "https://socialclub.rockstargames.com", "genre": "sandbox", "platforms": ["pc", "ps5", "xbox"]
        }
    ]
    expansions.extend(gtav_exp)

    # ==========================================
    # 3. EXPANSIONS FOR MAJOR GAMES (MAPS & TRICKS)
    # ==========================================
    core_exp = [
        # CS2 maps & tricks
        {
            "game_id": "cs2", "layer": "maps",
            "title": "Anubis B-Site Canal & Connector Control",
            "body": "Water control on Anubis is vital. Terrorists must smoke Palace and Canal crossfire, then flash over the temple arch to isolate the solo B-site anchor.",
            "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]
        },
        {
            "game_id": "cs2", "layer": "tactics",
            "title": "Overpass Long A Toilet & Fountain Execute",
            "body": "Take Fountain with molotov on Playground, push Toilets with two rifles, and throw monster smokes from T-spawn to split defense across both bomb sites.",
            "url": "https://counter-strike.net", "genre": "shooter", "platforms": ["pc"]
        },
        # Valorant maps & tricks
        {
            "game_id": "valorant", "layer": "maps",
            "title": "Bind Teleporter Usage & Hookah Choke Points",
            "body": "The B-Short to A-Lamps teleporter can be baited by throwing decoy utility or satchels through the portal to force defenders into turning around.",
            "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]
        },
        {
            "game_id": "valorant", "layer": "tactics",
            "title": "Lotus 3-Site Defensive Rotation Pacing",
            "body": "On 3-site maps like Lotus, leave 1 player anchor on C, 1 in A-Rubble, and rotate 3 mid defenders via the rotating doors to contest Tree room control.",
            "url": "https://playvalorant.com", "genre": "shooter", "platforms": ["pc"]
        },
        # Elden Ring maps & tricks
        {
            "game_id": "elden-ring", "layer": "maps",
            "title": "Leyndell Royal Capital Subterranean Shunning Grounds",
            "body": "Descend the deep well near Avenue Balcony to access the subterranean sewer maze leading to Mohg the Omen and the Frenzied Flame proscription.",
            "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]
        },
        {
            "game_id": "elden-ring", "layer": "tactics",
            "title": "Malenia Waterfowl Dance Dodge Spacing",
            "body": "When Malenia hovers for Waterfowl Dance: sprint away for the first flurry, roll forward into the second flurry at 0.5s, then walk forward and roll backward for the third flurry.",
            "url": "https://bandainamcoent.com/games/elden-ring", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]
        },
        # Cyberpunk maps & tricks
        {
            "game_id": "cyberpunk", "layer": "maps",
            "title": "Arasaka Tower Executive Penthouse Infiltration",
            "body": "During the finale, ascend the exterior mag-lev elevator to Arasaka penthouse. High-tier Netrunner decks can shut down Smasher's ICE remotely from security rooms.",
            "url": "https://cyberpunk.net", "genre": "rpg", "platforms": ["pc", "ps5", "xbox"]
        },
        # Resident Evil 4 maps & tricks
        {
            "game_id": "resident-evil-4", "layer": "maps",
            "title": "Castle Water Room Two-Tier Defense Strategy",
            "body": "In the Water Room (Hall of Water), snipe crossbow zealots on the upper balcony first with the rifle before turning crank handles with Ashley.",
            "url": "https://residentevil.com/re4", "genre": "story", "platforms": ["pc", "ps5", "xbox"]
        }
    ]
    expansions.extend(core_exp)

    check_isolation(expansions)
    return expansions


def main():
    buttons = get_button_actions()
    expansions = get_deep_expansions()

    out_buttons = INGEST_DIR / "canonical_button_mappings.json"
    out_exp = INGEST_DIR / "canonical_deep_expansions.json"

    out_buttons.write_text(json.dumps(buttons, indent=2, ensure_ascii=False), encoding="utf-8")
    out_exp.write_text(json.dumps(expansions, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"[OK] Wrote {len(buttons)} button mappings to {out_buttons.name}")
    print(f"[OK] Wrote {len(expansions)} deep expansions to {out_exp.name}")


if __name__ == "__main__":
    main()
