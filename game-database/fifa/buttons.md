# FIFA — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **FIFA** (`fifa`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `circle` | Shoot / Standing Tackle | Charges shot power gauge on attack; executes standing tackle on defense. | Green-timed finishing challenge: tap second time right at ball contact. | Hold L1 + Circle for chip shot over rushing goalkeeper. | 250 |
| ps5 | `cross` | Ground Pass / Contain | Delivers direct grounded pass to feet; in defense holds jockey contain. | Evaluates pass accuracy and release angle within 220ms window. | Tap L1 + Cross for 1-2 give-and-go pass with forward sprint trigger. | 220 |
| ps5 | `l2` | Shield Ball / Jockey Defense | Puts physical body between opponent and ball; defensive jockey stance. | Tests defensive lane interception reaction time without overcommitting. | Hold L2 + R2 for fast running jockey along lateral wingers. | 190 |
| ps5 | `r1` | Controlled Sprint / Second Man Press | High-agility close control dribble; calls AI teammate to pressure ball carrier. | Tests tight space navigation through slalom obstacle cones. | Hold R1 + Circle for precision finesse curl shot into upper 90. | 210 |
| ps5 | `square` | Lob Pass / Slide Tackle | Lofted aerial cross or clearance; executes sliding challenge on defense. | Measures crossing height and box placement timing. | Hold L1 + Square for early whipped cross into the corridor of uncertainty. | 240 |
| ps5 | `triangle` | Through Ball / Goalkeeper Rush | Threaded pass into open space ahead of runner; commands keeper off line. | Tests weight of pass matching the acceleration curve of attacker. | Hold L1 + Triangle for lofted through ball over center-backs. | 230 |
| xbox | `a` | Ground Pass / Contain | Ground pass to closest teammate; defensive contain. | Release pass under pressure within 200ms of tackle proximity. | Hold LB + A to trigger 1-2 pass return sprint. | 200 |
| ps5 | `l1` | L1 Bumper | Aim down sights, tactical block, or ability slot 1. | Sustained hold latency check with quick-release tracking. | Buffered during movement transitions for instant activation. | 110 |
| ps5 | `r2` | R2 Trigger | Primary fire, heavy slash, or throttle acceleration. | Dynamic trigger pull latency and rapid-tap burst verification. | Lead-in for primary offensive chains and sustained bursts. | 120 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
| ps5 | `r3` | R3 Click | Melee strike, target lock-on, or zoom toggle. | Thumbstick click responsiveness under directional pressure. | Crucial for panic-melee encounters and rapid target snapping. | 90 |
| xbox | `b` | B Button | Dodge roll, slide, or tactical drop. | Evaluates evasion release timing under pressure. | Cancels active animation windups into immediate safe recovery. | 130 |
| xbox | `x` | X Button | Reload, primary action, or quick strike. | Evaluates tap consistency and input queueing. | Buffered during weapon transitions for zero downtime. | 115 |
| xbox | `y` | Y Button | Weapon switch, weapon holstering, or ultimate charge. | High-speed toggle registration and double-tap detection. | Fast-swap technique to eliminate weapon draw recovery frames. | 110 |
| xbox | `lt` | LT Trigger | Precision ADS, shield raise, or defensive posture. | Evaluates impulse trigger travel and snap-to-aim threshold. | Pre-aiming key angles and anchoring team defensive lines. | 125 |
| xbox | `rt` | RT Trigger | Primary fire, power attack, or acceleration. | Hair-trigger reaction time and sustained trigger cycling. | Primary damage output across standard engagements. | 120 |
| pc | `mouse_left` | Left Click | Primary fire or light attack. | Zero-latency optical switch response verification. | Flick-aim clicking and sustained tracking consistency. | 80 |
| pc | `mouse_right` | Right Click | ADS, alt-fire, or parry. | Precision right-hand stability under high-DPI tracking. | Instant zoom and target acquisition for pinpoint accuracy. | 85 |
