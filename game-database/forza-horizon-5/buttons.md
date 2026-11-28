# Forza Horizon 5 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Forza Horizon 5** (`forza-horizon-5`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| xbox | `rt_gas` | Right Trigger (RT) | Accelerate the vehicle by applying throttle. | Gradual pressure increases RPM; full press for maximum torque. | Feathering the trigger during corners prevents wheel spin in RWD cars. | 100 |
| xbox | `lt_brake` | Left Trigger (LT) | Apply brakes or reverse when the vehicle is stationary. | Threshold braking detection; prevents lock-up without ABS. | Used in conjunction with steering for trail braking into apexes. | 100 |
| xbox | `a_handbrake` | A Button | Engage the emergency handbrake for sharp turns. | Instant rear wheel lock-up to initiate a drift. | Tap during a high-speed turn to initiate a 'Scandinavian Flick'. | 80 |
| xbox | `b_shift_up` | B Button | Shift to a higher gear (Manual transmission). | Optimal shift point verification at the redline. | Combine with LB (Clutch) for faster, damage-free gear changes. | 120 |
| xbox | `x_shift_down` | X Button | Shift to a lower gear (Manual transmission). | Engine braking verification during high-speed deceleration. | Rapid downshifting helps rotate the car during tight hairpins. | 120 |
| xbox | `y_rewind` | Y Button | Rewind time to correct a driving mistake. | Temporal state restoration to a previous checkpoint. | Used during practice to perfect a specific racing line or jump. | 150 |
| xbox | `lb_clutch` | Left Bumper (LB) | Engage the clutch for manual gear shifts. | Disengages engine from drivetrain to allow gear selection. | Clutch kicking is used to spike RPMs and maintain a drift. | 90 |
| xbox | `rb_view` | Right Bumper (RB) | Cycle through different camera perspectives. | Instantaneous FOV and perspective shift. | Switch to cockpit view for immersion or hood view for precision. | 150 |
| ps5 | `r2_gas_ps` | R2 | Accelerate the vehicle. | Adaptive trigger resistance simulates pedal pressure. | Modulating throttle to maintain traction on dirt surfaces. | 100 |
| ps5 | `l2_brake_ps` | L2 | Brake or reverse. | Haptic feedback indicates brake lock-up or ABS activation. | Left-foot braking while maintaining throttle for mid-corner stability. | 100 |
| ps5 | `cross_handbrake_ps` | Cross | Handbrake engagement. | Immediate rear axle locking. | Essential for 180-degree turns in tight urban circuits. | 80 |
| pc | `w_gas_pc` | W Key | Full throttle acceleration. | Binary input for maximum engine output. | Tapping W allows for micro-adjustments in low-grip scenarios. | 50 |
| pc | `s_brake_pc` | S Key | Full braking or reverse. | Binary input for maximum braking force. | Used with A/D keys to perform power slides. | 50 |
| pc | `space_handbrake_pc` | Spacebar | E-brake engagement. | Instantaneous friction application to rear tires. | Primary tool for initiating drift zones and skill chains. | 40 |
| xbox | `ls_steer` | Left Stick | Steer the vehicle left or right. | Analog input mapping for steering rack angle. | Counter-steering is required to catch a slide and maintain control. | 70 |
| xbox | `dpad_anna` | D-Pad Down | Activate ANNA (Automated Natural Navigation Assistant). | Menu overlay for GPS and race recommendations. | Quickly find the nearest race or event without opening the map. | 200 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Forza Horizon 5. | Verifies rapid input timing (100-150ms window) for responsive execution in Forza Horizon 5. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
