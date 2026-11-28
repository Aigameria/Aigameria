# Hollow Knight — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Hollow Knight** (`hollow-knight`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_cross` | Cross (X) | Jump and double jump (with Monarch Wings). | Verify jump height based on press duration and air-time control. | Essential for pogoing off enemies or spikes by combining with a downward Nail strike. | 100 |
| ps5 | `ps5_square` | Square | Standard Nail strike in the direction held. | Check for attack speed and hitbox activation frames. | Chain with directional inputs for upward or downward strikes (pogoing). | 150 |
| ps5 | `ps5_circle` | Circle | Focus Soul to heal or Cast Spells (Vengeful Spirit). | Measure Soul consumption and healing completion window. | Used after a knockback to safely recover health or mid-air for spell-based damage. | 800 |
| ps5 | `ps5_triangle` | Triangle | Dream Nail strike to collect Soul or enter dreams. | Verify wind-up animation frames before the strike connects. | Used on staggered bosses to refill Soul without dealing damage. | 600 |
| ps5 | `ps5_r1` | R1 | Dash forward (Mothwing Cloak). | Verify dash distance and cooldown reset upon touching ground. | Combine with Shade Cloak for invulnerability frames through enemies. | 200 |
| ps5 | `ps5_r2` | R2 | Super Dash (Crystal Heart). | Check charge-up time and horizontal flight velocity. | Cancel mid-flight with jump or dash to reach specific platforms. | 1200 |
| xbox | `xbox_a` | A | Jump and double jump. | Verify input latency for precise platforming in White Palace. | Hold for maximum height; tap for short hops over projectiles. | 100 |
| xbox | `xbox_x` | X | Nail attack. | Test rapid-fire Nail strikes with Quick Slash charm equipped. | Primary source of Soul generation upon hitting enemies. | 150 |
| xbox | `xbox_b` | B | Focus/Cast. | Verify spell release timing for Vengeful Spirit. | Can be modified by Shaman Stone for increased damage and size. | 250 |
| xbox | `xbox_y` | Y | Dream Nail. | Check interaction with NPCs and environmental dream objects. | Hold to teleport to a set Dream Gate location. | 600 |
| pc | `pc_space` | Space | Jump. | Standard jump height verification. | Used in conjunction with WASD for directional movement. | 100 |
| pc | `pc_x` | X | Attack. | Check keyboard polling rate for frame-perfect pogoing. | Hold for Nail Arts (Great Slash) if bound to charge. | 150 |
| pc | `pc_z` | Z | Focus/Cast. | Verify Soul consumption per spell cast. | Essential for Descending Dark i-frame abuse. | 250 |
| pc | `pc_c` | C | Dash. | Verify horizontal displacement. | Used to reset movement momentum in mid-air. | 200 |
| pc | `pc_tab` | Tab | Open Map. | Check UI overlay transition speed. | Quickly check current room location in sprawling zones. | 50 |
| pc | `pc_q` | Q | Quick Cast. | Verify spell fires on button press rather than release. | Optimal for DPS as it bypasses the Focus wind-up. | 50 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Hollow Knight. | Verifies rapid input timing (100-150ms window) for responsive execution in Hollow Knight. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
