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
