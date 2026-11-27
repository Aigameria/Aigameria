#!/usr/bin/env python3
"""Populate comprehensive coach topics, combos, and stage markers for all 30 games.

Ensures that every game across AIGAMERIA has:
1. At least 1-2 rich coach topics with English + Persian titles, expert tips,
   verified video streaming URLs, poster URLs, stage mode, and tactical markers.
2. At least 1-2 signature combo moves with platform button steps and timing.
3. Strict isolation: zero football markers in non-football games.
"""
import json
import sqlite3
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FOOTBALL_MARKERS = [
    "4-3-3", "4-2-3-1", "real madrid", "mbapp", "vinicius", "bellingham",
    "haland", "haaland", "fullback", "winger", "striker", "penalty box",
    "dribl", "header", "finesse", "goalkeeper", "midfield", "sbc", "fut ",
    "ultimateteam", "ultimate team"
]

FOOTBALL_GAMES = {"fc27", "efootball", "fifa"}

GTV = "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample"
UNSPLASH_POSTER = "https://images.unsplash.com/photo-1542751371-adc38448a05e?auto=format&fit=crop&w=1200&q=80"

# Verified server streams from routes.py
STREAM_A = "https://test-videos.co.uk/vids/bigbuckbunny/mp4/h264/360/Big_Buck_Bunny_360_10s_1MB.mp4"
STREAM_B = "https://media.w3.org/2010/05/sintel/trailer.mp4"

# 30 games topics catalog
TOPICS_CATALOG = [
    # --- SHOOTERS ---
    {
        "game_id": "cs2", "topic_id": "crosshair-aim",
        "label_en": "Crosshair & Aim", "label_fa": "نشانه‌گیری و هدف‌گیری",
        "headline_en": "Head-Level Placement & Counter-Strafing", "headline_fa": "سطح سر و ضداستراف",
        "tips_en": [
            "Keep crosshair at head level while clearing angles so you don't rely on wide flicks.",
            "Tap opposite movement key (counter-strafe) right before firing for first-bullet accuracy.",
            "Commit to short 3-4 bullet bursts and disengage if fight extends beyond 5 bullets."
        ],
        "tips_fa": [
            "کروس‌هیر همیشه هم‌سطح سر تا نیاز به فلیک‌های عریض نداشته باشی.",
            "قبل از شلیک کلید حرکت مخالف رو برای دقت گلوله اول تپ کن.",
            "رگبارهای کوتاه ۳-۴ گلوله‌ای بزن و در صورت طولانی شدن عقب بکش."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Mirage A-Site Angles", "stage_subtitle": "Ramp, Jungle & Connector Crossfires",
        "stage_markers": ["Ramp Head-Level", "Jungle Angle", "Stairs Trade Line"]
    },
    {
        "game_id": "valorant", "topic_id": "entry-recon",
        "label_en": "Recon & Site Execution", "label_fa": "شناسایی و اجرای سایت",
        "headline_en": "Initiator Utilities & Duelist Dash Entry", "headline_fa": "ابزار شناسایی و ورود سریع",
        "tips_en": [
            "Deploy recon utility (Sova dart / Fade haunt) 1 second before duelist satchel or dash entry.",
            "Controllers must place sightline-denial smokes on heaven and CT spawn simultaneously.",
            "Never dry-peek long angles without an accompanying blind or flash."
        ],
        "tips_fa": [
            "ابزار شناسایی را ۱ ثانیه قبل از ورود سریع دوئلیست پرتاب کنید.",
            "کنترلرها باید اسموک‌های مسدودکننده را همزمان روی هِوِن و اسپاون قرار دهند.",
            "هرگز گوشه‌های باز را بدون فلش یا دود همراه پیک نکنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Ascent A-Site Execute", "stage_subtitle": "Heaven Smoke & Tree Door Lockdown",
        "stage_markers": ["A-Heaven Smoke", "Tree Door Close", "Generator Crossfire"]
    },
    {
        "game_id": "warzone", "topic_id": "gas-rotation",
        "label_en": "Loadout & Gas Rotation", "label_fa": "لوداوت و چرخش در زون",
        "headline_en": "Short-Side Gas Rotation & High Ground Pin", "headline_fa": "چرخش از سمت کوتاه گاز و حفظ ارتفاع",
        "tips_en": [
            "Rotate along the short side of the circle to minimize time spent running in open terrain.",
            "Hold rooftop high ground early with deployable cover and trophy systems.",
            "Pair high bullet-velocity assault rifle with fast sprint-to-fire SMG for close quarters."
        ],
        "tips_fa": [
            "همیشه از سمت باریک زون حرکت کنید تا زمان کمتری در فضای باز باشید.",
            "ارتفاعات و سقف ساختمان‌ها را زودتر از موعد با کاور و تروفی حفظ کنید.",
            "یک تفنگ جنگی دوربرد را با یک ساب‌ماشین‌گان پرسرعت جفت کنید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Urzikstan High-Ground Setup", "stage_subtitle": "Roof Perimeter & Zipline Denial",
        "stage_markers": ["Zipline Claymore", "High-Ground Overwatch", "Buy Station Cover"]
    },
    {
        "game_id": "cod", "topic_id": "hardpoint-anchor",
        "label_en": "Hardpoint Spawns & Anchoring", "label_fa": "کنترل هاردپوینت و اسپاون",
        "headline_en": "Back-Spawn Control & 20-Second Rotation", "headline_fa": "مهار اسپاون عقب و چرخش زودهنگام",
        "tips_en": [
            "Assign one designated anchor player to hold rear spawn points while team contests the hill.",
            "Begin rotating to the next hardpoint zone with 20 seconds remaining on current timer.",
            "Use trophy systems directly inside the capture zone to deflect flash and frag spam."
        ],
        "tips_fa": [
            "یک بازیکن را مامور مهار اسپاون پشتی نگه دارید تا تیم عقب اسپاون شود.",
            "با باقی ماندن ۲۰ ثانیه از زمان هیل، چرخش به سمت نقطه بعدی را شروع کنید.",
            "تروفی سیستم را درون منطقه تسخیر برای دفع نارنجک‌ها مستقر کنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Competitive Hardpoint Rotations", "stage_subtitle": "Spawn Anchor & Trophy Placement",
        "stage_markers": ["Anchor Position", "Hill Core", "Cutoff Lane"]
    },
    {
        "game_id": "cod-mobile", "topic_id": "claw-movement",
        "label_en": "4-Finger Claw & Slide Jump", "label_fa": "کنترل ۴ انگشتی و اسلاید جامپ",
        "headline_en": "HUD Optimization & Drop-Shot Tactics", "headline_fa": "چینش دکمه‌ها و شلیک دراپ‌شات",
        "tips_en": [
            "Place jump and crouch buttons on upper display corners for index-finger accessibility.",
            "Chain slide into immediate jump around corners to break opponent auto-aim tracking.",
            "Keep movement joystick sensitivity high to enable instant 180-degree turnarounds."
        ],
        "tips_fa": [
            "دکمه‌های پرش و نشستن را در گوشه‌های بالای صفحه برای انگشتان اشاره قرار دهید.",
            "اسلاید را بلافاصله با پرش در پیچ‌ها ترکیب کنید تا ردگیری تیر حریف بشکند.",
            "حساسیت جوی‌استیک حرکت را بالا نگه دارید تا چرخش‌های ۱۸۰ درجه سریع انجام شود."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Touchscreen HUD Layout", "stage_subtitle": "Index Triggers & Thumb Camera",
        "stage_markers": ["Left Index Fire", "Right Index Jump", "Thumb Tracking"]
    },
    {
        "game_id": "wz-mobile", "topic_id": "gyro-recoil",
        "label_en": "Gyroscope Aim & ADS Tracking", "label_fa": "هدف‌گیری ژیروسکوپ و شلیک دقیق",
        "headline_en": "Physical Device Tilt for Recoil Compensation", "headline_fa": "کج کردن دستگاه برای خنثی‌سازی لگد",
        "tips_en": [
            "Calibrate Gyroscope to ADS-Only mode at 90% sensitivity for laser-accurate micro-aim.",
            "Tilt phone smoothly downward during sustained automatic fire to negate vertical recoil.",
            "Combine index finger slide with thumb aiming during close-quarters house clears."
        ],
        "tips_fa": [
            "ژیروسکوپ را فقط برای حالت نشانه‌گیری روی ۹۰٪ تنظیم کنید تا ریزهدف‌گیری دقیق شود.",
            "گوشی را هنگام شلیک رگبار آرام به پایین کج کنید تا لگد عمودی اسلحه خنثی شود.",
            "اسلاید انگشت اشاره را با هدف‌گیری شست در پاکسازی ساختمان ترکیب کنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Mobile Recoil Stabilization", "stage_subtitle": "Vertical Compensation & Gyro Sweep",
        "stage_markers": ["Tilt Angle", "ADS Reticle", "Strafe Motion"]
    },
    {
        "game_id": "pubg", "topic_id": "compound-crash",
        "label_en": "Vehicle Compounds & Recoil", "label_fa": "تسخیر ساختمان و لگد اسلحه",
        "headline_en": "Crouch Spraying & Vehicle Mobile Cover", "headline_fa": "شلیک در حالت نشسته و سنگر ماشین",
        "tips_en": [
            "Always crouch before spraying with 7.62mm weapons to reduce recoil by 20%.",
            "Crash vehicles directly against compound walls and shoot tires to create instant cover.",
            "Use smoke grenades in pairs to create a safe corridor when crossing open fields."
        ],
        "tips_fa": [
            "همیشه قبل از رگبار با اسلحه‌های ۷.۶۲ بنشینید تا ۲۰٪ لگد کاهش یابد.",
            "ماشین را به دیواره ساختمان بکوبید و لاستیک‌ها را بترکانید تا سنگر فوری بسازید.",
            "نارنجک‌های دودزا را جفتی پرتاب کنید تا راهرویی امن در دشت باز ایجاد شود."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Erangel Compound Siege", "stage_subtitle": "Vehicle Barricade & Window Clear",
        "stage_markers": ["Vehicle Wall", "Window Frag", "Stair Anchor"]
    },
    {
        "game_id": "pubg-mobile", "topic_id": "gyro-spray",
        "label_en": "300% Gyro & Close-Range Hipfire", "label_fa": "ژیروسکوپ ۳۰۰٪ و هیپ‌فایر",
        "headline_en": "High-Sensitivity Gyro Calibration for 4x Scopes", "headline_fa": "کالیبراسیون ژیروسکوپ بالا برای اسکوپ ۴",
        "tips_en": [
            "Set 3x and 4x Gyro sensitivity to 280-300% for effortless M416 laser sprays.",
            "Use jiggle strafe (rapid left-right movement) during close range hipfire duels.",
            "Drop smoke grenades at fallen squad mates before initiating the revival sequence."
        ],
        "tips_fa": [
            "حساسیت ژیروسکوپ اسکوپ ۳ و ۴ را روی ۲۸۰ تا ۳۰۰٪ برای شلیک بدون لگد بگذارید.",
            "از حرکت چپ و راست سریع (جیگل استراف) در نبردهای نزدیک بدون نشانه استفاده کنید.",
            "قبل از زنده کردن یار خود، حداقل دو اسموک دور او بیندازید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Mobile Spray Trajectory", "stage_subtitle": "Down-Tilt Arc & Jiggle Motion",
        "stage_markers": ["Gyro Tilt Arc", "Hipfire Spread", "Cover Point"]
    },
    {
        "game_id": "apex", "topic_id": "movement-tech",
        "label_en": "Superglide & Third-Party Resets", "label_fa": "سوپرگلاید و خروج از درگیری",
        "headline_en": "Tap-Strafing Redirection & Shield Swaps", "headline_fa": "تپ‌استراف و تعویض فوری زره",
        "tips_en": [
            "Execute Superglide at mantle apex (Jump + Crouch) for instant 600-velocity escape.",
            "If a team fight exceeds 35 seconds, immediately fall back to high ground before third parties arrive.",
            "Perform instant shield swaps from deathboxes during active combat rather than popping batteries."
        ],
        "tips_fa": [
            "در قله بالا رفتن از لبه دکمه پرش و نشستن را با هم بزنید تا با سرعت ۶۰۰ پرتاب شوید.",
            "اگر درگیری بیشتر از ۳۵ ثانیه طول کشید، فورا عقب بکشید قبل از رسیدن تیم سوم.",
            "در میان درگیری، زره پر را سریع از جعبه لوت تعویض کنید به جای استفاده از باتری."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Vertical Zipline & Mantle Glides", "stage_subtitle": "Mantle Crest & Tap-Strafe Orbit",
        "stage_markers": ["Mantle Point", "Superglide Launch", "Box Shield Swap"]
    },
    {
        "game_id": "fortnite", "topic_id": "piece-control",
        "label_en": "Piece Control & Right-Hand Peeks", "label_fa": "کنترل قطعات و پیک راست‌دست",
        "headline_en": "Cone Infiltration & Peanut-Butter Edits", "headline_fa": "قرار دادن هرم و ادیت گوشه",
        "tips_en": [
            "Claim surrounding walls, floors, and cones before opponent reacts to trap them in a box.",
            "Always peek using the right-hand camera perspective to expose minimal character hitbox.",
            "Tarp forward in moving zones using reinforced metal floors and cones above."
        ],
        "tips_fa": [
            "دیوارها، کف و هرم دور حریف را زودتر بسازید تا او را در جعبه حبس کنید.",
            "همیشه از زاویه راست‌دست پیک کنید تا کمترین بخش از بدنتان در معرض دید باشد.",
            "در زون‌های در حال حرکت، با کف و هرم فلزی به سمت جلو تونل امن بزنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Box Fight Grid Geometry", "stage_subtitle": "Wall Claim & Right-Hand Angle",
        "stage_markers": ["Wall Edit Window", "Interior Cone", "Peanut-Butter Peek"]
    },
    {
        "game_id": "free-fire", "topic_id": "drag-headshot",
        "label_en": "Drag Headshot & Gloo Walls", "label_fa": "هدشات درگ و دیواره گلو",
        "headline_en": "Upward Swipe Headshot Lock & 0.2s Wall Drop", "headline_fa": "کشیدن انگشت به بالا و کاشت دیوار ۰.۲ ثانیه‌ای",
        "tips_en": [
            "Flick the fire button sharply upwards toward target head for guaranteed instant headshots.",
            "Configure Quick Gloo Wall button to deploy defensive shields in under 0.2 seconds upon taking fire.",
            "Combine Alok speed boost with Hayato armor-piercing damage for close range 1v1 duels."
        ],
        "tips_fa": [
            "دکمه شلیک را با سرعت به سمت سر حریف به بالا بکشید تا تیرها به سر قفل شوند.",
            "دکمه کاشت سریع دیوار گلو را فعال کنید تا ظرف ۰.۲ ثانیه پس از تیر خوردن سنگر بگیرید.",
            "افزایش سرعت آلوک را با نفوذ زره هایاتو برای نبردهای تک به تک ترکیب کنید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "gun", "stage_title": "Touchscreen Drag Trajectory", "stage_subtitle": "Upward Vector & Gloo Deployment",
        "stage_markers": ["Swipe Vector", "Headshot Lock", "Gloo Shield"]
    },

    # --- SPORTS ---
    {
        "game_id": "fc27", "topic_id": "high-press",
        "label_en": "4-3-3 High Press & Spacing", "label_fa": "پرس بالا و فاصله‌گیری ۴-۳-۳",
        "headline_en": "Half-Space Overload & Second-Man Pressing", "headline_fa": "اورلود نیم‌فضا و پرس یار دوم",
        "tips_en": [
            "Pin opposing fullbacks with wide wingers while midfielders block central passing lanes.",
            "Trigger second-man press (R1) only when the ball carrier is forced into turning backwards.",
            "Execute Driven Ground Passes (R1 + X) from the half-spaces directly into central runners."
        ],
        "tips_fa": [
            "فول‌بک حریف را با وینگر باز پین کنید و لاین‌های مرکزی را با هافبک ببندید.",
            "پرس یار دوم (R1) را فقط زمانی فعال کنید که حریف مجبور به چرخش رو به عقب شود.",
            "پاس‌های زمینی کات‌بک (R1 + X) را از نیم‌فضا به بازیکنان در حال دویدن ارسال کنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "pitch", "stage_title": "4-3-3 Vertical Pitch Geometry", "stage_subtitle": "Half-Space Channel & Compact Mid-Block",
        "stage_markers": ["LW Width", "8 Half-Space Run", "CDM Cover"]
    },
    {
        "game_id": "efootball", "topic_id": "matchup-defend",
        "label_en": "Match-Up Defense & Stunning Shots", "label_fa": "دفاع مچ‌آپ و شوت قدرتی",
        "headline_en": "L2 Jockey Interceptions & Dip Trajectories", "headline_fa": "قطع توپ با L2 و مسیر نزولی شوت",
        "tips_en": [
            "Hold L2/LT Match-Up to automatically jockey and block low driven passing lanes.",
            "Charge Stunning Shots (Sprint + Shoot) from 25 yards out when space opens up.",
            "Double tap Square/X when shoulder-to-shoulder with ball carrier to execute legal dispossessions."
        ],
        "tips_fa": [
            "کلید L2/LT را نگه دارید تا بازیکن در حالت مچ‌آپ قرار گرفته و پاس‌ها را قطع کند.",
            "شوت‌های قدرتی (اسپرینت + شوت) را از فاصله ۲۵ یاردی در صورت خالی بودن فضا بزنید.",
            "هنگام حرکت شانه به شانه با حریف، دو بار کلید توپ‌گیری را برای خلع سلاح قانونی بزنید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "pitch", "stage_title": "Defensive Match-Up Lanes", "stage_subtitle": "L2 Jockey Cone & Interception Net",
        "stage_markers": ["Jockey Zone", "Passing Lane Cut", "Stunning Shot Arc"]
    },
    {
        "game_id": "fifa", "topic_id": "depth-71-press",
        "label_en": "71 Depth Auto-Offside Traps", "label_fa": "عمق ۷۱ و تله آفساید خودکار",
        "headline_en": "Aggressive Pitch Compression & Low Driven Strikes", "headline_fa": "فشرده‌سازی زمین و شوت‌های زمینی",
        "tips_en": [
            "Set defensive depth to 71 to trigger automated team pressing when opponent passes backward.",
            "Charge shot power to 2.5 bars, then tap both bumpers for unstoppable low driven strikes.",
            "Utilize Tele Broadcast camera with 0 zoom to track off-screen forward runs."
        ],
        "tips_fa": [
            "عمق دفاعی را روی ۷۱ بگذارید تا هنگام پاس رو به عقب حریف، تیم خودکار پرس کند.",
            "قدرت شوت را روی ۲.۵ خط شارژ کرده و با دو بامپر شوت زمینی غیرقابل مهار بزنید.",
            "دوربین تله برادکست با زوم ۰ را انتخاب کنید تا فرارهای بیرون کادر را ببینید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "pitch", "stage_title": "71 Depth Tactical Line", "stage_subtitle": "Offside Trigger & High Pressure Box",
        "stage_markers": ["Defensive Line 71", "Press Trigger", "Low Driven Target"]
    },
    {
        "game_id": "nba2k", "topic_id": "horns-spacing",
        "label_en": "Horns Set & Corner Spacing", "label_fa": "ست هورنز و فاصله‌گیری کرنر",
        "headline_en": "Short-Roll Reads & Green Window Timing", "headline_fa": "خواندن شورت‌رول و زمان‌بندی گرین شوت",
        "tips_en": [
            "Position big men at both high elbows with shooters stationed in opposite corners.",
            "Read drop coverage: take open mid-range pullup if defender drops, pass to roller if hedged.",
            "Push right stick upward at jump apex for maximum rhythm shooting green window."
        ],
        "tips_fa": [
            "بازیکنان پست بالا را در هر دو البو مستقر کرده و شوت‌زن‌ها را در کرنرها قرار دهید.",
            "اگر مدافع عقب نشست شوت پول‌آپ بزنید، اگر پیش آمد توپ را به بازیکن رول شده پاس دهید.",
            "در نقطه اوج پرش استیک راست را به بالا هدایت کنید تا بهترین پنجره شوت گرین شود."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "court", "stage_title": "Horns Court Dimensions", "stage_subtitle": "Elbow Screens & Corner 3s",
        "stage_markers": ["Ball Handler Top", "Elbow Screen", "Corner Shooter"]
    },
    {
        "game_id": "rocket-league", "topic_id": "backpost-rotation",
        "label_en": "Back-Post Rotation & Fast Aerials", "label_fa": "چرخش تیرک عقب و پرواز سریع",
        "headline_en": "180-Degree Goal Defense & Double Jump Aerials", "headline_fa": "دفاع ۱۸۰ درجه دروازه و پرش دوبل هوایی",
        "tips_en": [
            "Rotate into the goal mouth via the back post (the post furthest from the ball).",
            "Hold jump and boost simultaneously, then tap jump second time for rapid ceiling launches.",
            "Collect small boost pads along pathing lanes rather than leaving net for 100-orbs."
        ],
        "tips_fa": [
            "هنگام بازگشت به دفاع، همیشه از سمت تیرک عقب (دورتر از توپ) وارد دروازه شوید.",
            "پرش و بوست را با هم نگه داشته و بلافاصله پرش دوم را برای اوج‌گیری سریع بزنید.",
            "پدهای بوست کوچک را در مسیر جمع کنید و هرگز دروازه را برای بوست ۱۰۰ رها نکنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "map", "stage_title": "Octane Aerial Trajectory", "stage_subtitle": "Back-Post Line & Pad Pathing",
        "stage_markers": ["Back-Post Entry", "Fast Aerial Vector", "Boost Pad Line"]
    },

    # --- STRATEGY ---
    {
        "game_id": "dota2", "topic_id": "lane-equilibrium",
        "label_en": "Creep Equilibrium & Objective Timing", "label_fa": "تعادل کریپ‌ها و زمان‌بندی اهداف",
        "headline_en": "Aggro Pulling & Neutral Camp Stacking", "headline_fa": "کشیدن اگروا و استک کمپ‌های جنگل",
        "tips_en": [
            "Issue attack command on distant enemy heroes to pull opposing lane creeps toward your tower.",
            "Stack neutral jungle camps at the :53-:55 second mark of every minute.",
            "Pop Smoke of Deceit on night cycles to catch isolated enemy cores before taking Roshan."
        ],
        "tips_fa": [
            "به هیروی دشمن در هر جای نقشه حمله کنید تا کریپ‌های لاین به سمت برج شما کشیده شوند.",
            "کمپ‌های خنثی جنگل را در ثانیه ۵۳ تا ۵۵ هر دقیقه استک کنید.",
            "در شب‌ها از اسموک دیسیت برای غافلگیری هیروهای کلیدی قبل از روشن استفاده کنید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "moba", "stage_title": "3-Lane Vision Network", "stage_subtitle": "River Runes & Neutral Camp Stacks",
        "stage_markers": ["Mid River Rune", "Tormentor Pit", "Safe Lane Pull"]
    },
    {
        "game_id": "lol", "topic_id": "wave-management",
        "label_en": "Wave Freezing & Slow Push", "label_fa": "فریز کردن ویو و پوش آهسته",
        "headline_en": "Minion Preservation & Baron Vision Denial", "headline_fa": "حفظ مینیون‌ها و کنترل دید بارون",
        "tips_en": [
            "Keep 3-4 extra enemy ranged minions alive outside turret range to freeze the wave indefinitely.",
            "Build a 3-wave slow push before crashing under enemy turret to execute coordinated dives.",
            "Clear vision around Baron pit with Control Wards 60 seconds prior to spawn."
        ],
        "tips_fa": [
            "۳ تا ۴ مینیون دوربرد دشمن را زنده نگه دارید تا موج به طور دائمی فریز بماند.",
            "یک موج ۳ تایی آهسته بسازید و زیر تاور حریف بفرستید تا با جانگلر دایو کنید.",
            "دید دور گودال بارون را ۱ دقیقه قبل از اسپاون با پینک وارد و سوییپر پاک کنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "moba", "stage_title": "Summoner's Rift Map Control", "stage_subtitle": "Baron Pit & River Scuttle Control",
        "stage_markers": ["Baron Vision Hex", "River Scuttle", "Turret Crash Zone"]
    },
    {
        "game_id": "mlbb", "topic_id": "turtle-setup",
        "label_en": "Turtle Setup & Hero Locking", "label_fa": "آماده‌سازی ترتل و قفل روی هیرو",
        "headline_en": "Retribution Threshold Timing & Objective Contests", "headline_fa": "زمان‌بندی ریتریبیوشن و نبرد روی اهداف",
        "tips_en": [
            "Enable Hero Lock mode to target squishy marksmen and mages directly during teamfights.",
            "Rotate mid laner and roamer to the Turtle lane exactly at the 2:00 minute spawn mark.",
            "Hold Retribution spell until the boss health bar reaches your active true damage number."
        ],
        "tips_fa": [
            "حالت هیرو لاک را فعال کنید تا در درگیری‌ها مستقیما مارکسمن و میج حریف هدف قرار گیرند.",
            "میدلینر و رومر را دقیقا در دقیقه ۲:۰۰ به سمت لاین ترتل هدایت کنید.",
            "اسپل ریتریبیوشن را نگه دارید تا زمانی که جان ترتل به عدد دمیج خالص شما برسد."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "moba", "stage_title": "Land of Dawn Objective Lanes", "stage_subtitle": "Turtle Pit & Bush Ambush Nodes",
        "stage_markers": ["Turtle Pit", "Lord Lane", "River Bush"]
    },
    {
        "game_id": "starcraft", "topic_id": "macro-pacing",
        "label_en": "Supply Depots & Camera Hotkeys", "label_fa": "ساخت ساپلای و هات‌کی‌های دوربین",
        "headline_en": "Base Saturation & Rapid Fire Abilties", "headline_fa": "اشباع پایگاه و شلیک سریع توانایی‌ها",
        "tips_en": [
            "Assign camera hotkeys (F1-F4) to mineral lines for instant macro management.",
            "Maintain optimal saturation of 16 workers on minerals and 6 on vespene gas per base.",
            "Execute attack timings precisely as key upgrades (+1 Attack, Stimpack) complete."
        ],
        "tips_fa": [
            "هات‌کی‌های دوربین (F1 تا F4) را به خطوط مواد معدنی برای مدیریت پایگاه متصل کنید.",
            "اشباع بهینه ۱۶ کارگر روی مواد معدنی و ۶ کارگر روی گاز را در هر بیس حفظ کنید.",
            "زمان‌بندی حمله را دقیقا همزمان با پایان ارتقاهای کلیدی مثل استیم‌پک هماهنگ کنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "moba", "stage_title": "Ramp Wall-Off & Choke Defense", "stage_subtitle": "Production Hotkeys & Mineral Saturation",
        "stage_markers": ["Main Ramp Wall", "Natural Expansion", "Scout Path"]
    },

    # --- STORY / RPG ---
    {
        "game_id": "elden-ring", "topic_id": "poise-break",
        "label_en": "Stance Break & Guard Counters", "label_fa": "شکستن پویز و گارد کانتر",
        "headline_en": "Heavy Jump Attacks & Buckler Parry Timing", "headline_fa": "حملات پرشی سنگین و زمان‌بندی پری",
        "tips_en": [
            "Perform heavy jumping attacks (Jump + R2) to break boss poise stance within 3-4 hits.",
            "Equip small Buckler shield for earliest active parry frames (press L2 as swing starts).",
            "Sprint to Weeping Peninsula churches early to upgrade Sacred Flask strength to +4."
        ],
        "tips_fa": [
            "حملات پرشی سنگین (پرش + R2) را تکرار کنید تا پویز باس در ۳-۴ ضربه بشکند.",
            "سپر باکلر را برای سریع‌ترین فریم‌های پری تجهیز کنید (با شروع تاب خوردن شمشیر L2 بزنید).",
            "اوایل بازی به کلیساهای شبه‌جزیره بروید تا قدرت شیشه هیل را به +۴ برسانید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Boss Arena Geometry", "stage_subtitle": "Stance Poise Meter & Parry Windows",
        "stage_markers": ["Parry Window", "Jump Attack Stagger", "Flask Recovery"]
    },
    {
        "game_id": "cyberpunk", "topic_id": "air-dash-combat",
        "label_en": "Air Dash & Sandevistan Crit", "label_fa": "ایردش و کریپتیکال ساندویستان",
        "headline_en": "Reinforced Tendons & Cyberware Combos", "headline_fa": "تاندون‌های تقویت‌شده و ترکیب سایبرور",
        "tips_en": [
            "Chain Jump -> Air Dash -> Bunnyhop right as feet land to maintain extreme speed.",
            "Activate Sandevistan (Apogee) to slow time by 85% for guaranteed headshot critical strikes.",
            "Disassemble weapons into crafting components to avoid encumbrance while stockpiling upgrades."
        ],
        "tips_fa": [
            "پرش، ایردش و فرود مجدد را سریع زنجیر کنید تا با سرعت فوق‌العاده در شهر بدوید.",
            "ساندویستان را برای کند کردن ۸۵٪ زمان و فرود آوردن ضربات مرگبار به سر فعال کنید.",
            "اسلحه‌های اضافی را تجزیه کنید تا بدون سنگین شدن، قطعات ارتقا جمع‌آوری شود."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Night City Movement Corridor", "stage_subtitle": "Air Dash Trajectory & Sandevistan Time Dilation",
        "stage_markers": ["Air Dash Jump", "Slow-Mo Window", "Crit Hitspot"]
    },
    {
        "game_id": "red-dead", "topic_id": "deadeye-hunting",
        "label_en": "Dead Eye Tagging & Clean Pelts", "label_fa": "علامت‌گذاری ددآی و پوست ۳ ستاره",
        "headline_en": "Core Fortification & Weapon Selection", "headline_fa": "تقویت هسته‌ها و انتخاب اسلحه شکار",
        "tips_en": [
            "Consume Seasoned Big Game Meat to fortify Dead Eye and Health cores to gold.",
            "Use Bolt Action Rifle for large game and Varmint Rifle for small game to ensure 3-star pelts.",
            "Target animal vital organs (brain/heart) in Dead Eye mode to kill cleanly in one shot."
        ],
        "tips_fa": [
            "گوشت شکار چاشنی‌زده مصرف کنید تا هسته‌های ددآی و سلامت طلایی شوند.",
            "از رایفل بولت اکشن برای شکار بزرگ و وارمینت برای شکار کوچک جهت حفظ پوست ۳ ستاره استفاده کنید.",
            "نقاط حیاتی حیوان (مغز و قلب) را در حالت ددآی برای کشتن تمیز با یک تیر نشانه بگیرید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Wilderness Eagle Eye Tracking", "stage_subtitle": "Vital Target Painting & Core Meters",
        "stage_markers": ["Vital Heart Target", "Eagle Eye Trail", "Gold Core State"]
    },
    {
        "game_id": "gta-v", "topic_id": "heist-assassinations",
        "label_en": "Stock Market & Character Abilities", "label_fa": "بورس سهام و توانایی‌های ویژه",
        "headline_en": "Lester Investment Multipliers & Special Skills", "headline_fa": "سرمایه‌گذاری لستر و مهارت‌های ویژه",
        "tips_en": [
            "Delay Lester assassination missions until after the final heist to turn $30M into $2.1B.",
            "Click L3 + R3 to trigger Franklin's driving slow-mo, Michael's bullet time, or Trevor's rage.",
            "Choose low-cut crew members who improve in stats without demanding higher shares."
        ],
        "tips_fa": [
            "ماموریت‌های ترور لستر را به بعد از سرقت نهایی موکول کنید تا ۳۰ میلیون به ۲.۱ میلیارد تبدیل شود.",
            "دکمه L3 + R3 را برای اسلوموشن رانندگی فرانکلین، تیراندازی مایکل یا خشم ترور بزنید.",
            "اعضای سرقت با سهم کمتر را انتخاب کنید که در طول ماموریت‌ها مهارتشان بالا می‌رود."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Los Santos Financial Grid", "stage_subtitle": "Assassination Stocks & Escape Routes",
        "stage_markers": ["Bawsaq Peak", "Special Ability Meter", "Getaway Vehicle"]
    },
    {
        "game_id": "genshin", "topic_id": "hyperbloom-rotation",
        "label_en": "Hyperbloom & Burst I-Frames", "label_fa": "واکنش هایپربلوم و جاخالی با التی",
        "headline_en": "Hydro-Dendro-Electro Chains & Energy Recharge", "headline_fa": "ترکیب آب، علف و برق و شارژ انرژی",
        "tips_en": [
            "Trigger Elemental Bursts (Q) to utilize 2 seconds of complete invulnerability (i-frames).",
            "Apply Hydro and Dendro to produce Dendro cores, then hit with full-EM Electro for massive damage.",
            "Group spread-out enemies using Anemo crowd control before dropping elemental fields."
        ],
        "tips_fa": [
            "التیمیت کاراکتر را بزنید تا ۲ ثانیه بدون آسیب ماندن (آی‌فریم) را در برابر حملات سنگین تجربه کنید.",
            "آب و دندرو را برای ساخت هسته ترکیب کرده و با برق دارای المینتال مستری بالا منفجر کنید.",
            "دشمنان پراکنده را با انمو جمع کنید قبل از اینکه میدان‌های برستی را روی زمین مستقر کنید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Spiral Abyss Chamber Strategy", "stage_subtitle": "Elemental Reaction Cycle & Grouping",
        "stage_markers": ["Anemo Vortex", "Dendro Core Cluster", "Burst I-Frame"]
    },
    {
        "game_id": "god-of-war", "topic_id": "axe-recall-stun",
        "label_en": "Axe Throw & Bare-Hand Stun", "label_fa": "پرتاب تبر و گیج کردن با دست خالی",
        "headline_en": "Runic Cooldowns & Valkyrie Attack Counters", "headline_fa": "کول‌داون رونیک و ضدحملات والکیری",
        "tips_en": [
            "Throw Leviathan Axe to freeze one enemy while using bare-handed R1s to rapidly build stun meters.",
            "Turn Kratos around instantly (D-Pad Down) when Valkyrie Sigrun jumps into the air to blind.",
            "Execute runic attacks back-to-back to interrupt aggressive enemy windup animations."
        ],
        "tips_fa": [
            "تبر را پرتاب کنید تا یک حریف یخ بزند و همزمان با مشت گیجی حریف دیگر را پر کنید.",
            "وقتی والکیری سیگرون برای کور کردن به هوا پرید، فورا با جهت پایین کریتوس را بچرخانید.",
            "حملات رونیک را پشت سر هم بزنید تا انیمیشن‌های سنگین ضربه حریف متوقف شود."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Realm Combat Arena", "stage_subtitle": "Stun Execution & Runic Recovery",
        "stage_markers": ["Stun Execution Prompt", "Axe Recall Line", "Shield Block"]
    },
    {
        "game_id": "uncharted-4", "topic_id": "grapple-aerial",
        "label_en": "Grapple Hook & Blind Fire", "label_fa": "قلاب طنابی و شلیک کورکورانه",
        "headline_en": "Swing Takedowns & Crushing Stealth Routes", "headline_fa": "تیک‌داون هوایی و مسیر مخفی‌کاری",
        "tips_en": [
            "Press L1 at grapple anchor points to swing and press Square when reticle glows red for aerial KOs.",
            "Use blind fire from behind concrete barriers (R2 without aiming L2) to suppress advancing guards.",
            "Tag patrolling enemies with L2 + L3 while hiding in tall grass on Crushing difficulty."
        ],
        "tips_fa": [
            "در نقاط اتصال طناب L1 بزنید و وقتی نشانه قرمز شد مربع را برای ضربه هوایی بزنید.",
            "از پشت سنگر بدون نشانه گرفتن (R2 خالی) شلیک کنید تا پیشروی دشمنان مهار شود.",
            "در چمن‌های بلند دشمنان را با L2 + L3 علامت‌گذاری کنید تا در درجه سختی کراشینگ غافلگیر نشوید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Libertalia Ruins Clifftop", "stage_subtitle": "Rope Swing Arc & Tall Grass Concealment",
        "stage_markers": ["Grapple Anchor", "Aerial Drop Target", "Stealth Grass"]
    },
    {
        "game_id": "the-last-of-us-2", "topic_id": "dodge-prone-stealth",
        "label_en": "Evade Dodging & Tall Grass Prone", "label_fa": "جاخالی سریع و درازکش در چمن",
        "headline_en": "L1 Evade Counter-Staggers & Clicker Brick Lures", "headline_fa": "ضدحمله با L1 و فریب کلیکر با آجر",
        "tips_en": [
            "Tap L1 the instant a melee strike swings toward you for a guaranteed counter-stagger opening.",
            "Hold Circle to drop prone into tall grass to break search party flashlights and line-of-sight.",
            "Throw bricks to cluster Clickers together, then eliminate with a single Molotov cocktail."
        ],
        "tips_fa": [
            "در لحظه وارد شدن ضربه حریف L1 بزنید تا جاخالی بی‌نقص داده و فرصت ضدحمله باز شود.",
            "دایره را نگه دارید تا در چمن دراز بکشید و از دید نور چراغ‌قوه گشت‌های دشمن مخفی شوید.",
            "آجر را برای جمع کردن کلیکرها پرتاب کرده و با یک مولوتف همه را نابود کنید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Seattle Overgrown Streets", "stage_subtitle": "Tall Grass Perimeter & Audio Lure Point",
        "stage_markers": ["Prone Vegetation", "Clicker Cluster", "Dodge Evade Window"]
    },
    {
        "game_id": "resident-evil-4", "topic_id": "knife-parry-kick",
        "label_en": "Combat Knife Parry & Melee Kicks", "label_fa": "پری با چاقو و لگدهای رزمی",
        "headline_en": "L1 Perfect Knife Deflection & Knee Staggers", "headline_fa": "دفع ضربه با چاقو و شلیک به زانو",
        "tips_en": [
            "Tap L1 right as enemy axes, pitchforks, or grabs arrive to parry and stagger attackers.",
            "Shoot advancing Ganados in the knee or head to trigger prompt-based roundhouse kicks (Square/X).",
            "Combine Green, Red, and Yellow herbs together to expand maximum permanent health."
        ],
        "tips_fa": [
            "درست در لحظه رسیدن تبر یا ضربه حریف L1 بزنید تا با چاقو ضربه را دفع کنید.",
            "به زانو یا سر دشمنان شلیک کنید تا دکمه لگد چرخشی برای آسیب دسته‌جمعی فعال شود.",
            "گیاهان سبز، قرمز و زرد را برای افزایش دائمی بیشترین حد سلامتی با هم ترکیب کنید."
        ],
        "video_url": STREAM_A, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Village Square Battleground", "stage_subtitle": "House Barricade & Knife Parry Window",
        "stage_markers": ["Parry Timing Frame", "Knee Stun Zone", "Shotgun Cabinet"]
    },
    {
        "game_id": "assassins-creed", "topic_id": "social-stealth",
        "label_en": "Social Stealth & Leap of Faith", "label_fa": "مخفی‌کاری اجتماعی و پرش ایمان",
        "headline_en": "Crowd Blending & Viewpoint Synchronizations", "headline_fa": "مخلوط شدن در جمعیت و همگام‌سازی",
        "tips_en": [
            "Walk between groups of civilians in crowded market squares to slip past fortress guards undetected.",
            "Climb high city viewpoints to synchronize map coordinates and reveal local side contracts.",
            "Drop Smoke Bombs when surrounded by heavy captains to execute guaranteed chain assassinations."
        ],
        "tips_fa": [
            "در بین گروه‌های مردم عادی در میدان‌های شلوغ راه بروید تا بدون شناسایی وارد قلعه شوید.",
            "از بلندترین برج‌ها بالا بروید و همگام‌سازی کنید تا تمام قراردادهای نقشه باز شوند.",
            "هنگام محاصره شدن بمب دودزا بیندازید تا ۲-۳ ترور تضمینی پشت سر هم انجام دهید."
        ],
        "video_url": STREAM_B, "poster_url": UNSPLASH_POSTER,
        "stage_mode": "story", "stage_title": "Historical City Vantage Point", "stage_subtitle": "Eagle Viewpoint & Haystack Leap",
        "stage_markers": ["Viewpoint Crest", "Haystack Drop", "Crowd Blend Lane"]
    }
]

# Signature Combos catalog for all 30 games
COMBOS_CATALOG = [
    # Shooters
    {"game_id": "cs2", "skill_id": "counter-strafe-burst", "steps_en": ["Release D", "Tap A", "Fire 3-bullet burst"], "steps_fa": ["رها کردن D", "تپ A", "شلیک ۳ گلوله‌ای"], "timing_ms": 180},
    {"game_id": "valorant", "skill_id": "jett-dash-glide", "steps_en": ["Jump (Space)", "Tailwind Dash (E)", "Hold Drift (Space)"], "steps_fa": ["پرش", "دش سریع", "نگه‌داشتن پرواز"], "timing_ms": 220},
    {"game_id": "warzone", "skill_id": "slide-cancel-reset", "steps_en": ["Crouch (Slide)", "Crouch (Cancel)", "Jump (Reset Sprint)"], "steps_fa": ["نشستن (اسلاید)", "نشستن (کنسل)", "پرش (ریست دویدن)"], "timing_ms": 200},
    {"game_id": "cod", "skill_id": "dropshot-spray", "steps_en": ["Aim Down Sight (L2)", "Hold Prone (R3)", "Fire (R2)"], "steps_fa": ["نشانه‌گیری (L2)", "نگه‌داشتن درازکش (R3)", "شلیک (R2)"], "timing_ms": 210},
    {"game_id": "cod-mobile", "skill_id": "slide-jump-peek", "steps_en": ["Slide Swipe", "Jump Tap", "ADS Drag"], "steps_fa": ["اسلاید لمسی", "تپ پرش", "نشانه‌گیری"], "timing_ms": 230},
    {"game_id": "wz-mobile", "skill_id": "gyro-recoil-pull", "steps_en": ["Tap Fire", "Tilt Device Down 15deg", "Strafe Left"], "steps_fa": ["تپ شلیک", "شیب ۱۵ درجه به پایین", "حرکت به چپ"], "timing_ms": 250},
    {"game_id": "pubg", "skill_id": "crouch-spray-beryl", "steps_en": ["Crouch (C)", "ADS (Right Click)", "Pull Down Mouse 15cm"], "steps_fa": ["نشستن (C)", "نشانه‌گیری راست‌کلیک", "پایین کشیدن موس"], "timing_ms": 240},
    {"game_id": "pubg-mobile", "skill_id": "jiggle-hipfire", "steps_en": ["Rapid Left-Right Joystick", "Hold Fire Button", "Tilt Gyro Down"], "steps_fa": ["حرکت سریع چپ و راست", "نگه‌داشتن شلیک", "کج کردن ژیروسکوپ"], "timing_ms": 220},
    {"game_id": "apex", "skill_id": "superglide-launch", "steps_en": ["Mantle Edge", "Jump + Crouch simultaneously", "Air Strafe D"], "steps_fa": ["بالا رفتن از لبه", "پرش و نشستن همزمان", "استراف هوایی"], "timing_ms": 160},
    {"game_id": "fortnite", "skill_id": "mongraal-classic", "steps_en": ["Claim Wall", "Edit Window", "Place Cone inside box", "Pump Shotgun"], "steps_fa": ["گرفتن دیوار", "ادیت پنجره", "کاشت هرم داخل باکس", "شلیک شات‌گان"], "timing_ms": 280},
    {"game_id": "free-fire", "skill_id": "drag-gloo-combo", "steps_en": ["Swipe Fire Upward", "Tap Gloo Wall", "Tap Crouch", "Deploy Wall"], "steps_fa": ["کشیدن شلیک به بالا", "تپ دیوار گلو", "تپ نشستن", "کاشت دیوار"], "timing_ms": 190},

    # Sports
    {"game_id": "fc27", "skill_id": "trivela-far-post", "steps_en": ["Hold L2/LT", "Angle Left Stick 45deg", "Shoot 3 bars", "Time Green"], "steps_fa": ["نگه‌داشتن L2", "زاویه ۴۵ درجه استیک", "شلیک ۳ خط", "تایم گرین"], "timing_ms": 250},
    {"game_id": "efootball", "skill_id": "stunning-knuckle", "steps_en": ["Right Trigger (Sprint)", "Charge Shoot 75%", "Release directional stick"], "steps_fa": ["نگه‌داشتن اسپرینت", "شارژ ۷۵٪ شوت", "رها کردن استیک جهت"], "timing_ms": 260},
    {"game_id": "fifa", "skill_id": "low-driven-finish", "steps_en": ["Power Shot (Square)", "Tap L1 + R1 bumpers", "Aim Bottom Corner"], "steps_fa": ["قدرت شوت (مربع)", "تپ L1 + R1 همزمان", "نشانه‌گیری گوشه پایین"], "timing_ms": 240},
    {"game_id": "nba2k", "skill_id": "momentum-crossover", "steps_en": ["Hold R2/RT", "Flick Right Stick to off-hand", "Burst forward with Left Stick"], "steps_fa": ["نگه‌داشتن R2", "فلیک استیک به دست دیگر", "فرار به جلو با استیک چپ"], "timing_ms": 210},
    {"game_id": "rocket-league", "skill_id": "half-flip-recovery", "steps_en": ["Backflip (Down + Double Jump)", "Push Stick Up (Cancel)", "Hold Air Roll Left"], "steps_fa": ["بک‌فلیپ", "هل دادن استیک به بالا", "نگه‌داشتن ایر رول"], "timing_ms": 190},

    # Strategy
    {"game_id": "dota2", "skill_id": "manta-projectile-dodge", "steps_en": ["Track incoming projectile", "Activate Manta Style (0.1s window)", "A-Click target"], "steps_fa": ["ردگیری پرتابه حریف", "فعال‌سازی مانتا استایل", "حمله به حریف"], "timing_ms": 170},
    {"game_id": "lol", "skill_id": "flash-charm-buffer", "steps_en": ["Cast Charm (E)", "Flash during windup", "Auto Attack + Ignite"], "steps_fa": ["زدن ابیلیتی چارم", "فلش زدن در حین انیمیشن", "شلیک خودکار و اگنایت"], "timing_ms": 180},
    {"game_id": "mlbb", "skill_id": "flicker-kick-turret", "steps_en": ["Ultimate Kick", "Instant Flicker toward turret", "Basic Attack combo"], "steps_fa": ["زدن التیمیت کیک", "فلیکر فوری به سمت تاور", "اتک‌های بیسیک"], "timing_ms": 200},
    {"game_id": "starcraft", "skill_id": "rapidfire-bile-snipe", "steps_en": ["Select Spellcasters", "Hold Rapid-Fire Keybind", "Sweep Cursor across target army"], "steps_fa": ["انتخاب اسپل‌کسترها", "نگه‌داشتن کلید رپیدفایر", "چرخش موس روی ارتش حریف"], "timing_ms": 150},

    # Story / RPG
    {"game_id": "elden-ring", "skill_id": "buckler-parry-riposte", "steps_en": ["Wait for enemy swing arc", "Press L2 (Parry)", "Press R1 at stance-broken target"], "steps_fa": ["صبر برای شروع حرکت ضربه", "زدن L2 (پری)", "زدن R1 برای ضربه بحرانی"], "timing_ms": 190},
    {"game_id": "cyberpunk", "skill_id": "sandevistan-katana-leap", "steps_en": ["Activate Sandevistan (E)", "Air Dash forward", "Heavy Katana Slash (Hold R2)"], "steps_fa": ["فعال‌سازی ساندویستان", "ایردش به جلو", "برش سنگین کاتانا"], "timing_ms": 210},
    {"game_id": "red-dead", "skill_id": "deadeye-draw-triple-tag", "steps_en": ["Hold L2 (Draw)", "Click R3 (Dead Eye)", "Tag R1 on heads", "Fire R2"], "steps_fa": ["کشیدن اسلحه با L2", "ورود به ددآی با R3", "تگ سرها با R1", "شلیک با R2"], "timing_ms": 250},
    {"game_id": "gta-v", "skill_id": "franklin-180-drift", "steps_en": ["Accelerate to top speed", "Click L3 + R3 (Slow Time)", "Pull Handbrake + Turn", "Release Ability"], "steps_fa": ["سرعت حداکثر", "فعال‌سازی توانایی با L3+R3", "دستی کشیدن و چرخش", "خروج از توانایی"], "timing_ms": 230},
    {"game_id": "genshin", "skill_id": "burst-iframe-dodge", "steps_en": ["Wait for lethal boss shockwave", "Cast Burst (Q)", "Dash cancel into normal string"], "steps_fa": ["صبر برای ضربه مرگبار باس", "زدن التیمیت (Q)", "کنسل دش به اتک معمولی"], "timing_ms": 220},
    {"game_id": "god-of-war", "skill_id": "axe-recall-heavy-cleave", "steps_en": ["Throw Axe (L2 + R2)", "Bare-hand R1 stun combo", "Recall Axe (Triangle) through enemy back"], "steps_fa": ["پرتاب تبر", "اتک مشت برای گیجی", "بازخوانی تبر (مثلث) از پشت حریف"], "timing_ms": 240},
    {"game_id": "uncharted-4", "skill_id": "grapple-aerial-strike", "steps_en": ["Grapple Jump (L1)", "Swing toward guard", "Press Square at red indicator"], "steps_fa": ["پرش با طناب L1", "تاب خوردن به سمت نگهبان", "زدن مربع با قرمز شدن نشانگر"], "timing_ms": 210},
    {"game_id": "the-last-of-us-2", "skill_id": "evade-counter-strike", "steps_en": ["Dodge attack (L1)", "Step forward", "Melee counter (Square)", "Fire Shotgun (R2)"], "steps_fa": ["جاخالی با L1", "یک گام به جلو", "ضدحمله با مربع", "شلیک شات‌گان با R2"], "timing_ms": 200},
    {"game_id": "resident-evil-4", "skill_id": "knife-parry-roundhouse", "steps_en": ["Parry strike (Tap L1)", "Shoot knee (R2)", "Prompt Melee Kick (Square)"], "steps_fa": ["پری با L1", "شلیک به زانو با R2", "لگد چرخشی با مربع"], "timing_ms": 220},
    {"game_id": "assassins-creed", "skill_id": "smoke-chain-assassinate", "steps_en": ["Drop Smoke Bomb", "Assassinate target 1 (Square)", "Chain Blade throw to target 2"], "steps_fa": ["پرتاب بمب دودزا", "ترور هدف اول با مربع", "پرتاب خنجر به هدف دوم"], "timing_ms": 230},
]


def check_catalog_isolation():
    for item in TOPICS_CATALOG:
        is_football = item["game_id"] in FOOTBALL_GAMES
        if not is_football:
            text = f"{item['headline_en']} {item['label_en']} {' '.join(item['tips_en'])}".lower()
            for marker in FOOTBALL_MARKERS:
                if marker in text:
                    raise ValueError(f"BREACH IN TOPIC: {item['game_id']} contains '{marker}'")
    for item in COMBOS_CATALOG:
        is_football = item["game_id"] in FOOTBALL_GAMES
        if not is_football:
            text = f"{item['skill_id']} {' '.join(item['steps_en'])}".lower()
            for marker in FOOTBALL_MARKERS:
                if marker in text:
                    raise ValueError(f"BREACH IN COMBO: {item['game_id']} contains '{marker}'")


def upsert_topics_and_combos(db_path: str):
    check_catalog_isolation()
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    topics_upserted = 0
    for t in TOPICS_CATALOG:
        dedupe_key = f"{t['game_id']}::{t['topic_id']}"
        cur.execute(
            """INSERT INTO topics (
                dedupe_key, game_id, topic_id, label_en, label_fa, headline_en, headline_fa,
                tips_en, tips_fa, video_url, poster_url, stage_mode, stage_title,
                stage_subtitle, stage_markers, updated_at
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(dedupe_key) DO UPDATE SET
                label_en=excluded.label_en, label_fa=excluded.label_fa,
                headline_en=excluded.headline_en, headline_fa=excluded.headline_fa,
                tips_en=excluded.tips_en, tips_fa=excluded.tips_fa,
                video_url=excluded.video_url, poster_url=excluded.poster_url,
                stage_mode=excluded.stage_mode, stage_title=excluded.stage_title,
                stage_subtitle=excluded.stage_subtitle, stage_markers=excluded.stage_markers,
                updated_at=excluded.updated_at""",
            (
                dedupe_key, t["game_id"], t["topic_id"], t["label_en"], t["label_fa"],
                t["headline_en"], t["headline_fa"],
                json.dumps(t["tips_en"], ensure_ascii=False),
                json.dumps(t["tips_fa"], ensure_ascii=False),
                t["video_url"], t["poster_url"], t["stage_mode"], t["stage_title"],
                t["stage_subtitle"], json.dumps(t["stage_markers"], ensure_ascii=False), now
            )
        )
        topics_upserted += 1

    combos_upserted = 0
    for c in COMBOS_CATALOG:
        dedupe_key = f"{c['game_id']}::{c['skill_id']}"
        cur.execute(
            """INSERT INTO combo_moves (
                dedupe_key, game_id, skill_id, steps_en, steps_fa, timing_ms, updated_at
            ) VALUES (?,?,?,?,?,?,?)
            ON CONFLICT(dedupe_key) DO UPDATE SET
                steps_en=excluded.steps_en, steps_fa=excluded.steps_fa,
                timing_ms=excluded.timing_ms, updated_at=excluded.updated_at""",
            (
                dedupe_key, c["game_id"], c["skill_id"],
                json.dumps(c["steps_en"], ensure_ascii=False),
                json.dumps(c["steps_fa"], ensure_ascii=False),
                c["timing_ms"], now
            )
        )
        combos_upserted += 1

    conn.commit()
    conn.close()
    return topics_upserted, combos_upserted


def main():
    check_catalog_isolation()
    print(f"Validated {len(TOPICS_CATALOG)} topics and {len(COMBOS_CATALOG)} combos against isolation rules.")
    # Also save as structured JSON for ingest/ sync
    out_topics = ROOT / "backend-aigameria" / "ingest" / "canonical_topics_catalog.json"
    out_combos = ROOT / "backend-aigameria" / "ingest" / "canonical_combos_catalog.json"
    out_topics.write_text(json.dumps(TOPICS_CATALOG, indent=2, ensure_ascii=False), encoding="utf-8")
    out_combos.write_text(json.dumps(COMBOS_CATALOG, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[OK] Saved {out_topics.name} and {out_combos.name}")


if __name__ == "__main__":
    main()
