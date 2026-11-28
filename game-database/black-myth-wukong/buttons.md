# Black Myth: Wukong — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Black Myth: Wukong** (`black-myth-wukong`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_square` | Square | Executes standard Light Attack combo with the staff. | Triggers immediate light attack animation sequence with 0ms startup delay. | Chains into Heavy Attack (Resolute Strike) after any light attack hit when focus points are available. | 100 |
| ps5 | `ps5_triangle` | Triangle | Executes Heavy Attack or consumes Focus Points for powerful stance strikes. | Initiates charge stance if held, or immediate heavy sweep if pressed once. | Used at the end of a light attack sequence to perform Resolute Strike or Tactical Retreat. | 150 |
| ps5 | `ps5_circle` | Circle | Performs a directional Dodge or Perfect Dodge if timed right before impact. | Executes quick-step evasion animation, granting invulnerability frames. | Can be followed immediately by a light attack counter or Cloud Step trigger. | 50 |
| ps5 | `ps5_cross` | Cross (X) | Jumps into the air to evade low attacks or initiate jump attacks. | Lifts character airborne with instant upward acceleration. | Press Light Attack or Heavy Attack mid-air for aerial staff strikes. | 80 |
| ps5 | `ps5_r1_square` | R1 + Square | Casts Cloud Step spell to leave a decoy and enter stealth. | Spawns a phantom decoy while rendering the Destined One invisible. | Follow up with a un-stealth heavy backstab attack for massive critical damage. | 200 |
| ps5 | `ps5_r1_triangle` | R1 + Triangle | Casts Immobilize spell to freeze target enemy in place. | Sends out a gold sigil wave that locks enemy animations upon contact. | Cast mid-combo to lock aggressive bosses mid-attack for uninterrupted focus accumulation. | 180 |
| ps5 | `ps5_r1_circle` | R1 + Circle | Casts Rock Solid spell to parry incoming melee strikes. | Turns body to iron for a split second to deflect incoming blows. | Successful deflection instantly restores focus and staggers lighter enemies. | 60 |
| ps5 | `ps5_l2_r2` | L2 + R2 | Activates equipped Spirit Transformation / Skill. | Consumes Spirit gauge to unleash selected transformation attack. | Provides invulnerability frames during initial transformation phase. | 250 |
| xbox | `xbox_x` | X Button | Performs standard Light Attack combo. | Fires light staff strike command instantly. | Base builder for accumulating Focus points across all staff stances. | 100 |
| xbox | `xbox_y` | Y Button | Performs Heavy Attack or discharges accumulated Focus Points. | Triggers heavy slam or charge up phase based on hold duration. | Cancels light attack recovery animations into heavy finisher moves. | 150 |
| xbox | `xbox_b` | B Button | Executes directional Dodge roll / quick-step evasion. | Triggers immediate evasion i-frames. | Perfect Dodge leaves behind a afterimage and generates half a focus point. | 50 |
| xbox | `xbox_a` | A Button | Jumps upward. | Triggers upward vertical motion. | Allows airborne staff heavy slam to crush grounded enemies. | 80 |
| pc | `pc_lmb` | Left Mouse Button | Performs basic Light Attack combo sequence. | Sends primary melee attack command on click. | Generates focus meter per successful strike. | 100 |
| pc | `pc_rmb` | Right Mouse Button | Performs Heavy Attack / Stance Finisher. | Triggers heavy strike or starts focus charging state. | Executes stance-specific variation when woven into light attack sequences. | 150 |
| pc | `pc_space` | Spacebar | Executes Dodge or Jump depending on key binding configuration. | Executes immediate evasion response. | Cancels recovery frames of light attack combo finishers. | 50 |
| pc | `pc_r` | R Key | Uses the Healing Gourd to restore Health and trigger soak effects. | Initiates gourd drinking animation. | Triggers activated curios and gourd soak buffs simultaneously. | 400 |
| pc | `pc_vessel` | F Key | Activates equipped Relic / Vessel (e.g., Wind Tamer, Weaver's Needle). | Triggers vessel active skill animation instantly. | Used to break boss ultimate channelings or purge environmental hazards. | 300 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Black Myth: Wukong. | Verifies rapid input timing (100-150ms window) for responsive execution in Black Myth: Wukong. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
