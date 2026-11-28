# F1 24 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **F1 24** (`f1-24`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_r2` | R2 Trigger | Accelerate the vehicle by applying throttle. | Gradual pressure increases RPM; haptic feedback simulates tire slip. | Modulate with L2 for trail braking or mid-corner stability. | 50 |
| ps5 | `ps5_l2` | L2 Trigger | Apply brakes to decelerate or stop. | Resistance increases near the lock-up point to simulate brake pressure. | Release slowly while turning to execute a perfect trail brake. | 50 |
| ps5 | `ps5_cross` | Cross (X) | Upshift to the next gear in manual transmission. | Instant gear change when the shift light indicator flashes purple. | Short-shift during low traction exits to prevent wheelspin. | 80 |
| ps5 | `ps5_square` | Square | Downshift to a lower gear. | Rapid downshifting helps engine braking during heavy deceleration. | Sync with braking zones to maintain optimal RPM for corner exits. | 80 |
| ps5 | `ps5_triangle` | Triangle | Activate Drag Reduction System (DRS). | Opens the rear wing flap when within 1 second of the car ahead. | Use immediately upon entering the DRS zone for maximum top speed. | 100 |
| ps5 | `ps5_circle` | Circle | Toggle ERS (Energy Recovery System) Overtake mode. | Deploys stored battery power for a significant horsepower boost. | Combine with DRS on long straights to complete a pass. | 120 |
| xbox | `xbox_rt` | Right Trigger | Throttle input for acceleration. | Linear input mapping for precise traction control management. | Ease off during lift-and-coast phases to save fuel. | 50 |
| xbox | `xbox_lt` | Left Trigger | Brake input for deceleration. | Vibration feedback alerts the player to impending front-wheel lock-up. | Heavy initial pressure followed by a smooth release into the apex. | 50 |
| xbox | `xbox_a` | A Button | Upshift gear. | Triggers the gear transition animation and torque curve shift. | Used in conjunction with the clutch for race starts. | 80 |
| xbox | `xbox_x` | X Button | Downshift gear. | Decrements the gear counter and increases engine braking force. | Rapid clicks for heavy braking zones like Turn 1 at Monza. | 80 |
| xbox | `xbox_y` | Y Button | Activate DRS. | Visual confirmation of the rear wing opening on the HUD. | Only available in designated zones during the race. | 100 |
| pc | `pc_space` | Spacebar | Engage Clutch. | Holds the engine at optimal RPM during the race start sequence. | Release when the five lights go out to launch the car. | 60 |
| pc | `pc_mfd_up` | Arrow Up | Navigate Multi-Function Display (MFD) menu. | Cycles through car setup options like Brake Bias and Differential. | Adjust Brake Bias forward for heavy braking zones while driving. | 150 |
| ps5 | `ps5_r1` | R1 Bumper | Open Multi-Function Display (MFD). | Displays real-time telemetry, tire wear, and engine temps. | Check tire carcass temperatures before a qualifying lap. | 100 |
| ps5 | `ps5_l1` | L1 Bumper | Radio Communication. | Opens the voice command or preset menu for the race engineer. | Request a pit stop or ask for a weather update. | 150 |
| pc | `pc_w` | W Key | Full Throttle (Digital Input). | Applies 100% acceleration instantly. | Best used with Traction Control 'Full' on keyboard setups. | 20 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in F1 24. | Verifies rapid input timing (100-150ms window) for responsive execution in F1 24. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
