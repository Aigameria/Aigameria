# Apex Legends — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Apex Legends** (`apex`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `circle` | Crouch / Slide | Initiates slide when moving, or enters crouch | Trainer checks slide cooldown recovery (2.5s) and fatigue bounce chaining | Sprint 3 steps -> hold circle -> jump | 100 |
| ps5 | `cross` | Jump / Superglide | Jumps or climbs terrain | Trainer measures 1-frame jump+crouch window at mantle apex for 400u/s superglide | Mantle edge -> jump+crouch at peak (16ms) | 16 |
| ps5 | `l1` | Tactical Ability | Deploys legend tactical (e.g. Phase, Grapple, Smoke, Stim) | Trainer calculates tactical launch angle and velocity trajectory | Aim 45 deg -> tap L1 -> air strafe | 120 |
| ps5 | `l1_r1` | Ultimate Ability | Triggers legend ultimate ability | Trainer monitors ultimate cooldown pacing and zone rotation placement | Deploy ultimate to secure ring high ground | 200 |
| ps5 | `l2` | Aim Down Sights (ADS) | Stabilizes optic zoom and tightens projectile spread | Trainer monitors ADS in-and-out quick scoping for shotgun peeks | Slide -> ADS -> shoot -> release ADS | 95 |
| ps5 | `r1` | Ping / Callout | Highlights enemy positions, loot, or rotation routes | Trainer evaluates ping accuracy and distance telemetry | Double tap R1 for enemy contact alert | 50 |
| ps5 | `r2` | Fire / Shoot | Fires equipped weapon | Trainer tracks recoil smoothing during high-velocity strafing | Strafe left/right while pulling trigger to eliminate recoil | 80 |
| ps5 | `r3` | Melee Strike | Deals 30 damage with physical melee strike | Trainer tests melee lunge tracking and door kick breaches | Double tap melee to kick door open | 110 |
| ps5 | `square` | Reload / Interact / Open Door | Reloads gun or interacts with doors and loot crates | Trainer checks door-blocking heal interaction mechanics | Block door with body -> hold square to shield swap | 150 |
| ps5 | `triangle` | Holster / Weapon Swap | Taps to swap guns, holds to holster for maximum sprint velocity (299 u/s) | Trainer evaluates holster frequency during repositioning | Hold triangle immediately upon leaving combat | 70 |
| xbox | `a` | Jump / Superglide | Jumps or climbs terrain | Trainer measures 1-frame jump+crouch window at mantle apex for 400u/s superglide | Mantle edge -> jump+crouch at peak (16ms) | 16 |
| xbox | `b` | Crouch / Slide | Initiates slide when moving, or enters crouch | Trainer checks slide cooldown recovery (2.5s) and fatigue bounce chaining | Sprint 3 steps -> hold circle -> jump | 100 |
| xbox | `l1_r1` | Ultimate Ability | Triggers legend ultimate ability | Trainer monitors ultimate cooldown pacing and zone rotation placement | Deploy ultimate to secure ring high ground | 200 |
| xbox | `lb` | Tactical Ability | Deploys legend tactical (e.g. Phase, Grapple, Smoke, Stim) | Trainer calculates tactical launch angle and velocity trajectory | Aim 45 deg -> tap L1 -> air strafe | 120 |
| xbox | `lt` | Aim Down Sights (ADS) | Stabilizes optic zoom and tightens projectile spread | Trainer monitors ADS in-and-out quick scoping for shotgun peeks | Slide -> ADS -> shoot -> release ADS | 95 |
| xbox | `rb` | Ping / Callout | Highlights enemy positions, loot, or rotation routes | Trainer evaluates ping accuracy and distance telemetry | Double tap R1 for enemy contact alert | 50 |
| xbox | `rs` | Melee Strike | Deals 30 damage with physical melee strike | Trainer tests melee lunge tracking and door kick breaches | Double tap melee to kick door open | 110 |
| xbox | `rt` | Fire / Shoot | Fires equipped weapon | Trainer tracks recoil smoothing during high-velocity strafing | Strafe left/right while pulling trigger to eliminate recoil | 80 |
| xbox | `x` | Reload / Interact / Open Door | Reloads gun or interacts with doors and loot crates | Trainer checks door-blocking heal interaction mechanics | Block door with body -> hold square to shield swap | 150 |
| xbox | `y` | Holster / Weapon Swap | Taps to swap guns, holds to holster for maximum sprint velocity (299 u/s) | Trainer evaluates holster frequency during repositioning | Hold triangle immediately upon leaving combat | 70 |
