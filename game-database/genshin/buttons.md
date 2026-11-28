# Genshin Impact — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Genshin Impact** (`genshin`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `dpad_down` | Party Switch 3 | Instant rotation swap to party member 3 | Trainer verifies battery energy particle absorption by main DPS | Generate particles -> switch to carry to catch energy | 60 |
| ps5 | `dpad_left` | Party Switch 4 | Instant rotation swap to party member 4 | Trainer measures full 4-character burst rotation loop duration | Cycle all 4 bursts inside 15-second DPS window | 60 |
| ps5 | `dpad_right` | Party Switch 2 | Instant rotation swap to party member 2 | Trainer checks buff snapshotting window on swap | Buff field active -> switch to main DPS | 60 |
| ps5 | `dpad_up` | Party Switch 1 | Instant rotation swap to party member 1 | Trainer measures team rotation cycling cadence (under 1.5s per character) | Skill -> switch -> Skill -> switch -> Burst | 60 |
| ps5 | `r1` | Sprint / Dash I-Frame | Consumes stamina for fast burst sprint with 200ms invulnerability window | Trainer measures double-dash dodge cadence | Dash through incoming projectile wave | 70 |
| ps5 | `r2` | Elemental Skill (E) | Unleashes character signature elemental attack or buff | Trainer evaluates Elemental Reaction application (Vaporize, Melt, Quicken) | Apply Hydro -> switch -> Pyro skill for 2x Vaporize | 110 |
| ps5 | `square` | Normal / Charged Attack | Delivers 5-hit sword string or holds for charged stamina attack | Trainer measures animation-cancel sprint dash on final attack string | 3 normal attacks -> jump/dash cancel backswing | 85 |
| ps5 | `triangle` | Elemental Burst (Q) | Triggers cinematic elemental burst with invulnerability frames (i-frames) | Trainer tests burst i-frame dodging through lethal boss sweeps | Time Elemental Burst during boss ground slam to take zero damage | 150 |
| xbox | `dpad_down` | Party Switch 3 | Instant rotation swap to party member 3 | Trainer verifies battery energy particle absorption by main DPS | Generate particles -> switch to carry to catch energy | 60 |
| xbox | `dpad_left` | Party Switch 4 | Instant rotation swap to party member 4 | Trainer measures full 4-character burst rotation loop duration | Cycle all 4 bursts inside 15-second DPS window | 60 |
| xbox | `dpad_right` | Party Switch 2 | Instant rotation swap to party member 2 | Trainer checks buff snapshotting window on swap | Buff field active -> switch to main DPS | 60 |
| xbox | `dpad_up` | Party Switch 1 | Instant rotation swap to party member 1 | Trainer measures team rotation cycling cadence (under 1.5s per character) | Skill -> switch -> Skill -> switch -> Burst | 60 |
| xbox | `rb` | Sprint / Dash I-Frame | Consumes stamina for fast burst sprint with 200ms invulnerability window | Trainer measures double-dash dodge cadence | Dash through incoming projectile wave | 70 |
| xbox | `rt` | Elemental Skill (E) | Unleashes character signature elemental attack or buff | Trainer evaluates Elemental Reaction application (Vaporize, Melt, Quicken) | Apply Hydro -> switch -> Pyro skill for 2x Vaporize | 110 |
| xbox | `x` | Normal / Charged Attack | Delivers 5-hit sword string or holds for charged stamina attack | Trainer measures animation-cancel sprint dash on final attack string | 3 normal attacks -> jump/dash cancel backswing | 85 |
| xbox | `y` | Elemental Burst (Q) | Triggers cinematic elemental burst with invulnerability frames (i-frames) | Trainer tests burst i-frame dodging through lethal boss sweeps | Time Elemental Burst during boss ground slam to take zero damage | 150 |
