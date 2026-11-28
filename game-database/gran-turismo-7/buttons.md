# Gran Turismo 7 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Gran Turismo 7** (`gran-turismo-7`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_r2` | R2 Trigger | Accelerate (Analog) | Gradual pressure increases throttle input; haptic feedback simulates tire grip loss. | Feathering the throttle mid-corner to maintain balance without inducing oversteer. | 100 |
| ps5 | `ps5_l2` | L2 Trigger | Brake (Analog) | Resistance increases to simulate hydraulic pressure; ABS vibration felt at threshold. | Used for trail braking to keep the nose tucked into the apex during entry. | 110 |
| ps5 | `ps5_r1` | R1 Button | Shift Up (Manual Transmission) | Instant gear engagement; visual shift light on HUD flashes at optimal RPM. | Short-shifting to prevent wheelspin on exit or to save fuel in endurance races. | 80 |
| ps5 | `ps5_l1` | L1 Button | Shift Down (Manual Transmission) | Downshifts with engine braking effect; prevents shift if RPM is too high. | Rapid downshifting during heavy braking zones to maximize engine braking torque. | 85 |
| ps5 | `ps5_cross` | Cross (X) | Confirm / Handbrake (Customizable) | Locks rear wheels instantly for sharp rotation in drift or rally modes. | Initiating a drift by flicking the steering and tapping the handbrake. | 120 |
| ps5 | `ps5_square` | Square | Reverse / Brake (Digital) | Full brake pressure applied instantly; less precision than L2 trigger. | Quickly engaging reverse after a spin to rejoin the track safely. | 130 |
| ps5 | `ps5_triangle` | Triangle | Change Camera View | Cycles between Cockpit, Bonnet, Chase, and Bumper views. | Switching to bumper view for better apex visibility in tight technical sections. | 150 |
| ps5 | `ps5_circle` | Circle | Nitro / Overtake System | Activates nitrous oxide or ERS boost if the car is equipped. | Deploying boost on the main straight to complete a slipstream overtake. | 90 |
| ps5 | `ps5_dpad_left` | D-Pad Left | MFD Scroll Left | Cycles through the Multi-Function Display (Fuel Map, TCS, Brake Balance). | Adjusting Brake Balance on the fly to compensate for tire wear. | 140 |
| ps5 | `ps5_dpad_right` | D-Pad Right | MFD Scroll Right | Cycles through the Multi-Function Display options. | Switching to the Weather Radar to check for incoming rain clouds. | 140 |
| ps5 | `ps5_dpad_up` | D-Pad Up | MFD Value Increase | Increases the value of the selected MFD setting (e.g., TCS level). | Increasing Traction Control when rain starts to fall to prevent hydroplaning. | 100 |
| ps5 | `ps5_dpad_down` | D-Pad Down | MFD Value Decrease | Decreases the value of the selected MFD setting. | Lowering the Fuel Map to 'Lean' (6) to extend a stint without pitting. | 100 |
| ps5 | `ps5_left_stick` | Left Stick | Steering | Precise lateral input; sensitivity scales with vehicle speed. | Counter-steering rapidly to catch a slide when the rear loses traction. | 50 |
| ps5 | `ps5_right_stick` | Right Stick | Look Around / Flash Lights | Free-look camera or flashing high beams (if clicked). | Checking the blind spot before moving across the track to defend a line. | 160 |
| ps5 | `ps5_touchpad` | Touchpad | Toggle HUD / Flash Headlights | Clears the screen of UI elements or signals other drivers. | Flashing lights to signal a slower car to move over during a blue flag. | 200 |
| ps5 | `ps5_options` | Options | Pause Menu | Brings up the pause menu with settings and retry options. | Accessing settings to adjust Force Feedback strength mid-session. | 250 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Gran Turismo 7. | Verifies rapid input timing (100-150ms window) for responsive execution in Gran Turismo 7. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
