# EA Sports FC 26 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **EA Sports FC 26** (`ea-fc-26`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_cross` | Cross (X) | Executes a short ground pass to the nearest teammate in the direction of the left stick. | Trainer shows a blue directional line; timing bar appears for power regulation. | Hold L1 for a give-and-go; hold R1 for a driven ground pass. | 100 |
| ps5 | `ps5_circle` | Circle | Performs a standard shot on goal or a standing tackle when defending. | Shot meter fills; green flash occurs if Timed Finishing is successful. | L1+R1+Circle triggers a Power Shot; R1+Circle triggers a Finesse Shot. | 150 |
| ps5 | `ps5_square` | Square | Sends a lobbed pass or cross into the box; performs a sliding tackle on defense. | Height indicator appears; landing zone is highlighted in training mode. | Double tap for a low cross; L1+Square for a high-arcing lob. | 200 |
| ps5 | `ps5_triangle` | Triangle | Plays a through ball into open space for a teammate to run onto. | Pathing trajectory is shown; pass lead distance is calculated based on player speed. | R1+Triangle for a Precision Through Ball; L1+Triangle for a Lobbed Through Ball. | 120 |
| ps5 | `ps5_l1` | L1 | Triggers a manual teammate run or switches the active player on defense. | A white arrow appears under the triggered player indicating their run path. | Hold while dribbling for Strafe Dribbling; use with Right Stick for Creative Runs. | 50 |
| ps5 | `ps5_r1` | R1 | Activates Controlled Sprint or calls a second defender for support. | Player keeps the ball closer to their feet while maintaining high speed. | R1 + Left Stick for Technical Dribbling; R1 + Pass for Driven Pass. | 50 |
| xbox | `xbox_a` | A Button | Standard ground pass to a teammate. | Visual feedback on pass accuracy and power level. | Hold LB for 1-2 pass initiation; hold RB for high-velocity ground pass. | 100 |
| xbox | `xbox_b` | B Button | Standard shot or clearance; standing tackle when out of possession. | Timed finishing window opens; vibration feedback on impact. | LB+RB+B for Power Shot; RB+B for Finesse Shot. | 150 |
| xbox | `xbox_x` | X Button | Lobbed pass, cross, or sliding tackle. | Targeting reticle appears in set-piece scenarios. | Double tap for ground cross; LB+X for scooped lob. | 200 |
| xbox | `xbox_y` | Y Button | Through ball into space; goalkeeper charge when defending. | Lead-pass indicator shows the intended destination of the ball. | RB+Y for Precision Pass; LB+Y for Over-the-top Through Ball. | 120 |
| pc | `pc_lmb` | Left Click | Shoot or primary defensive tackle. | Cursor-based aiming feedback on the goal face. | Shift+LMB for Power Shot (default mapping). | 80 |
| pc | `pc_rmb` | Right Click | Short pass or teammate contain. | Directional arrow follows mouse position. | Ctrl+RMB for Driven Pass. | 80 |
| ps5 | `ps5_l2` | L2 | Jockeying on defense or shielding the ball on offense. | Player lowers center of gravity; defensive stance widens. | L2+Circle for Flair Shot; L2+R2 for Fast Jockey. | 60 |
| ps5 | `ps5_r2` | R2 | Sprint; increases player movement speed to maximum. | Adaptive triggers provide resistance based on player fatigue. | R2 + Right Stick for Knock-on; R2 + L2 for manual positioning. | 40 |
| pc | `pc_w` | W Key | Through ball into space. | Visual line indicates the passing lane. | Q+W for Lobbed Through Ball. | 100 |
| pc | `pc_shift` | Left Shift | Sprint modifier. | Stamina bar depletes faster while held. | Shift + Directional keys for big touches. | 50 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in EA Sports FC 26. | Verifies rapid input timing (100-150ms window) for responsive execution in EA Sports FC 26. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
