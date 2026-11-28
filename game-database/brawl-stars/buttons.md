# Brawl Stars — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Brawl Stars** (`brawl-stars`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_left_stick` | Left Stick | Move Brawler in any direction. | Verify movement responsiveness and deadzone calibration. | Essential for strafing while aiming with the Right Stick. | 16 |
| ps5 | `ps5_right_stick` | Right Stick | Aim primary attack; release to fire. | Check drag-and-release accuracy for projectile Brawlers. | Used to lead shots ahead of moving targets. | 40 |
| ps5 | `ps5_r2` | R2 Trigger | Quick-fire primary attack at the nearest target. | Test auto-aim logic on stationary vs moving targets. | Spamming in close-quarters combat for maximum DPS. | 80 |
| ps5 | `ps5_l2` | L2 Trigger | Activate Super ability (when charged). | Verify Super deployment delay and area-of-effect indicators. | Chain with primary attacks to finish off high-health enemies. | 100 |
| ps5 | `ps5_r1` | R1 Bumper | Activate Gadget. | Confirm gadget charges decrement correctly upon use. | Use defensively to knock back enemies or offensively to close gaps. | 50 |
| ps5 | `ps5_l1` | L1 Bumper | Activate Hypercharge (when fully charged). | Monitor stat boosts and visual aura duration. | Activate before using Super for massive damage amplification. | 30 |
| xbox | `xbox_ls` | Left Stick | Character movement and navigation. | Ensure 360-degree input registration. | Used for 'juking' or dodging incoming projectiles. | 16 |
| xbox | `xbox_rs` | Right Stick | Manual aim for primary weapon. | Test sensitivity curves for long-range snipers like Piper. | Hold to aim, release to execute precision shots. | 45 |
| xbox | `xbox_rt` | Right Trigger | Quick-fire primary attack. | Verify auto-target priority (closest enemy vs objective). | Rapid fire for burst damage Brawlers like Colt. | 85 |
| xbox | `xbox_lt` | Left Trigger | Deploy Super ability. | Check for input lag during high-particle Super effects. | Often used as an escape tool or crowd control. | 110 |
| xbox | `xbox_rb` | Right Bumper | Trigger active Gadget. | Verify cooldown timer UI updates. | Pairs with movement to surprise enemies. | 60 |
| xbox | `xbox_lb` | Left Bumper | Trigger Hypercharge state. | Verify interaction with Super charge meter. | Best used when multiple enemies are grouped. | 40 |
| pc | `pc_wasd` | WASD Keys | Directional movement. | Check 8-way movement fluidity. | Standard navigation for emulator-based play. | 10 |
| pc | `pc_mouse_left` | Left Click | Aim and fire primary attack. | Test click-to-fire latency. | Precision aiming for throwers like Barley. | 20 |
| pc | `pc_space` | Spacebar | Activate Gadget. | Ensure keybind doesn't conflict with movement. | Quick reaction for defensive gadgets. | 50 |
| pc | `pc_f` | F Key | Activate Super ability. | Verify Super targeting reticle appears on key press. | Used for rapid Super deployment. | 70 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Brawl Stars. | Verifies rapid input timing (100-150ms window) for responsive execution in Brawl Stars. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
