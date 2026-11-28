# Palworld — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Palworld** (`palworld`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_cross` | Cross (X) | Jump / Open Paraglider / Ascend while swimming | Verifies jump height timing and immediate glider opening input response upon airborne state. | Used after slide-canceling to trigger high-speed horizontal glider momentum. | 100 |
| ps5 | `ps5_circle` | Circle | Crouch / Slide (while sprinting) / Dodge Roll | Checks invincibility frame (i-frame) activation and crouch state transition. | Initiate slide on downslopes before jumping into glider flight. | 120 |
| ps5 | `ps5_square` | Square | Interact / Reload weapon / Hold to open chests or build | Measures hold duration accuracy for crafting/building and quick tap for reloading. | Used to interact with workbenches, feed boxes, and downed Pals. | 200 |
| ps5 | `ps5_triangle` | Triangle | Mount Skill 3 / Open Mounted Pal Special Ability | Validates third skill slot activation while riding a Pal mount. | Chained after Mount Skill 1 and 2 for optimal cooldown burst rotation. | 150 |
| ps5 | `ps5_r2` | R2 Trigger | Primary Attack / Harvest (Mine/Chop) / Throw Pal Sphere (when aimed) | Tests weapon fire rates, pickaxe/axe swing cycles, and capture sphere release. | Hold to continuously swing melee tools or continuously fire automatic weapons. | 100 |
| ps5 | `ps5_l2` | L2 Trigger | Aim Down Sights (ADS) / Target Pal Sphere Aiming | Measures zoom response time and focus reticle stabilization. | Hold L2 to lock onto Pal weak points before pressing R2 to fire or throw sphere. | 80 |
| ps5 | `ps5_r1` | R1 Bumper | Use Active Partner Skill / Trigger Mounted Skill 1 | Registers instant Partner Skill execution like Mossanda's Grenade Launcher. | Tap while mounted to fire primary mount attack. | 100 |
| ps5 | `ps5_l1` | L1 Bumper | Open Command Wheel / Trigger Mounted Skill 2 | Tests quick radial menu popup for commanding Pals to attack or refrain. | Hold L1 to select direct Pal behaviors during active boss fights. | 100 |
| xbox | `xbox_a` | A Button | Jump / Glider Deployment | Verifies jump input and glider toggle mechanics. | Double-tap mid-air to immediately open paraglider. | 100 |
| xbox | `xbox_b` | B Button | Dodge Roll / Crouch / Slide | Evaluates combat roll i-frames against incoming boss attacks. | Press while sprinting down steep terrain to gain slide speed. | 120 |
| xbox | `xbox_x` | X Button | Interact / Reload Weapon | Tests prompt interaction speed and long-press mechanics. | Hold near structure blue-prints to accelerate manual crafting. | 200 |
| xbox | `xbox_y` | Y Button | Mount Ability / Partner Skill Trigger | Validates Partner Skill activation on Xbox controller layout. | Used while riding flyers or land mounts for special skill release. | 150 |
| xbox | `xbox_rt` | Right Trigger (RT) | Attack / Mine / Throw Sphere | Measures trigger depth threshold for weapon firing and harvesting. | Combine with LT aim for precise headshot targeting. | 100 |
| xbox | `xbox_lt` | Left Trigger (LT) | Aim Down Sights / Pal Sphere Trajectory Line | Checks camera zoom level and arc indicator rendering. | Hold to adjust sphere distance before releasing RT. | 80 |
| pc | `pc_space` | Spacebar | Jump / Deploy Paraglider / Ascend Flight | Confirms instant double-tap activation for glider flight. | Key component in the slide-glider momentum extension bug. | 100 |
| pc | `pc_c` | C Key | Crouch / Slide / Descend Flight | Measures speed transition from sprint into slope slide. | Sprint + C down a hill, then hit Space to launch forward. | 120 |
| pc | `pc_e` | E Key | Summon Pal / Recall Active Pal | Verifies immediate summon/recall delay to prevent Pal damage. | Recall Pal mid-attack animation of enemy boss to dodge fatal hits. | 100 |
| pc | `pc_f` | F Key | Interact / Hold to Build / Mount Pal | Checks continuous hold input handling for base work and riding. | Hold F to ride Pal, then use left mouse button for mounted attacks. | 200 |
| pc | `pc_q` | Q Key | Throw Selected Pal Sphere | Validates instant sphere throwing arc from hip or aim position. | Target back of status-effected Pal and press Q for high capture rates. | 100 |
| pc | `pc_rmb` | Right Mouse Button (RMB) | Aim Down Sights / Focus Pal Trajectory | Tests weapon aim toggle or hold responsiveness. | Hold RMB + Left Click to fire cross-bows and rifles with high accuracy. | 80 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Palworld. | Verifies rapid input timing (100-150ms window) for responsive execution in Palworld. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
