# Mobile Legends: Bang Bang — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Mobile Legends: Bang Bang** (`mlbb`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `basic_attack` | Basic Attack / Target Lock | Fires primary attack with minion/turret targeting options | Trainer evaluates priority target lock on enemy carry/mage | Tap hero icon to lock primary carry | 80 |
| mobile | `battle_spell` | Battle Spell (Flicker/Retribution) | Flicker teleport or Retribution jungle smite | Trainer measures Retribution smite timing on Lord/Turtle HP thresholds | Smite Lord at exact remaining HP threshold | 50 |
| mobile | `skill_1` | Skill 1 (Primary Spell) | Casts primary ability with directional drag aim | Trainer calculates skillshot trajectory lead prediction | Drag skill indicator ahead of enemy movement vector | 110 |
| mobile | `skill_2` | Skill 2 (Mobility/CC) | Casts crowd control or escape ability | Trainer tests reaction flash/escape timing against ganks | Cast dash over jungle terrain wall | 120 |
| mobile | `ultimate` | Ultimate Skill | Unleashes hero signature teamfight ultimate | Trainer tracks ultimate combo synergy and cooldown management | Wait for tank CC -> unleash ultimate burst | 180 |
| mobile | `virtual_joystick` | Movement Wheel | Controls hero position and pathing across lanes | Trainer measures stutter-step kiting movement between auto-attacks | Move -> attack -> move immediately to cancel backswing | 60 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Mobile Legends: Bang Bang. | Verifies rapid input timing (100-150ms window) for responsive execution in Mobile Legends: Bang Bang. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
| ps5 | `square` | Square ([]) | Primary attack, reload, or secondary interact. | Monitors tap vs hold activation state and trigger registration. | Combo link into heavy attack or immediate follow-up stance. | 115 |
| ps5 | `triangle` | Triangle (/\) | Heavy strike, weapon swap, or special ability activation. | Tests reaction windows during high-intensity tactical engagements. | Chains into stance shifts or ultimate finisher sequences. | 140 |
| ps5 | `l1` | L1 Bumper | Aim down sights, tactical block, or ability slot 1. | Sustained hold latency check with quick-release tracking. | Buffered during movement transitions for instant activation. | 110 |
| ps5 | `r1` | R1 Bumper | Light attack, fire mode swap, or grenade throw. | Verifies quick tap actuation and trigger return response. | Interleaved with primary attacks for maximum damage per second. | 110 |
| ps5 | `l2` | L2 Trigger | Precision aiming, parry timing, or secondary fire. | Analog trigger depth profiling from initial pull to bottom-out. | Synchronized with R2 for recoil control and pre-aiming corners. | 125 |
| ps5 | `r2` | R2 Trigger | Primary fire, heavy slash, or throttle acceleration. | Dynamic trigger pull latency and rapid-tap burst verification. | Lead-in for primary offensive chains and sustained bursts. | 120 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
| ps5 | `r3` | R3 Click | Melee strike, target lock-on, or zoom toggle. | Thumbstick click responsiveness under directional pressure. | Crucial for panic-melee encounters and rapid target snapping. | 90 |
| xbox | `a` | A Button | Jump, vault, or primary accept in Mobile Legends: Bang Bang. | Measures Xbox tactile face button actuation latency. | Chained into bunny-hops and traversal momentum preservation. | 120 |
| xbox | `b` | B Button | Dodge roll, slide, or tactical drop. | Evaluates evasion release timing under pressure. | Cancels active animation windups into immediate safe recovery. | 130 |
