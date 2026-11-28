# Mortal Kombat 1 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Mortal Kombat 1** (`mortal-kombat-1`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_square` | Square | Front Punch (1). Standard quick jab used for checking opponents and starting basic strings. | Registers a high-priority hit detection; requires 133ms response for frame-perfect punishes. | Primary starter for high-low mixups and the foundation for the 1, 2, 4 string sequence. | 133 |
| ps5 | `ps5_triangle` | Triangle | Back Punch (2). Heavier punch with more reach, often leading to launchers or overheads. | Verifies hit-stun duration; essential for confirming into special move cancels. | Used in mid-air juggles to maintain height before a Kameo assist extension. | 150 |
| ps5 | `ps5_cross` | Cross | Front Kick (3). Low-profile or mid kick used for spacing and keeping opponents at bay. | Checks for low-hitbox registration and recovery frames on block. | Often used after a dash-cancel to reset pressure or initiate a low-starter combo. | 160 |
| ps5 | `ps5_circle` | Circle | Back Kick (4). High-damage heavy kick, frequently used as a combo ender or sweep. | Measures the knockback distance and recovery window for follow-up projectiles. | Critical for hard knockdown setups and corner carry sequences. | 180 |
| ps5 | `ps5_r1` | R1 | Kameo Assist. Summons the selected secondary fighter to perform a specific assist move. | Tests the resource bar depletion and recharge rate of the Kameo meter. | Can be used as an 'Ambush' during active frames or a 'Summon' during neutral. | 100 |
| ps5 | `ps5_r2` | R2 | Block. Reduces incoming damage and prevents chip death from most special moves. | Validates 'Up-Block' timing against overhead jump-ins. | Combined with directional inputs for Flawless Blocks or Breakers. | 50 |
| xbox | `xbox_x` | X | Front Punch (1). Quickest attack option for interrupting enemy pressure. | Monitors frame data for 'Down 1' (D1) pokes to steal turns. | Essential for 'tick throws' when the opponent is conditioned to block. | 133 |
| xbox | `xbox_y` | Y | Back Punch (2). Powerful strike used to punish whiffs at mid-range. | Calculates the optimal window for 'Cancel into Special' inputs. | Main component of the '2, 1, 2' string for many characters. | 150 |
| xbox | `xbox_a` | A | Front Kick (3). Versatile kick that can lead into overhead or low variations. | Ensures the player can hit-confirm into a Fatal Blow. | Used in the corner to relaunch opponents after a Kameo pop-up. | 160 |
| xbox | `xbox_b` | B | Back Kick (4). Long-range heavy kick for punishing back-dashes. | Verifies the 'Crushing' properties or armor-breaking capabilities. | Standard ender for maximum damage in meterless combos. | 180 |
| xbox | `xbox_rb` | RB | Kameo Assist. Triggers the partner character's unique offensive or defensive utility. | Checks the synchronization between main fighter and Kameo animations. | Used to make unsafe special moves safe on block. | 100 |
| xbox | `xbox_rt` | RT | Block / Meter Burn. Hold to block or tap with a special move to enhance it. | Measures the 1-bar Super Meter consumption for EX moves. | Required for 'Breakers' (Forward + Block) while being hit. | 50 |
| pc | `pc_j` | J | Front Punch. Default keyboard mapping for the fastest light attack. | Validates input latency on high-refresh-rate monitors. | Used for rapid pokes to maintain frame advantage. | 133 |
| pc | `pc_i` | I | Back Punch. Default keyboard mapping for heavy punch attacks. | Tests the buffering system for complex directional inputs. | Key for air-to-air encounters and jumping attacks. | 150 |
| pc | `pc_k` | K | Front Kick. Default keyboard mapping for light kick attacks. | Checks the transition from crouching to standing kick states. | Primary tool for 'shimmy' tactics to bait whiffs. | 160 |
| pc | `pc_l` | L | Back Kick. Default keyboard mapping for heavy kick attacks. | Verifies the recovery frames of the 'Sweep' (Down + L) move. | Used to finish strings with a hard knockdown. | 180 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Mortal Kombat 1. | Verifies rapid input timing (100-150ms window) for responsive execution in Mortal Kombat 1. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
