# Warzone Mobile — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Warzone Mobile** (`wz-mobile`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `ads_button` | ADS Optic | Engages weapon optic | Trainer verifies center-point alignment before touch | Pre-aim target -> press ADS | 95 |
| mobile | `crouch_button` | Slide Cancel Touch | Initiates slide and cancels for speed boost | Trainer tracks touch screen slide cancel cadence | Slide icon -> jump icon in 200ms | 110 |
| mobile | `plate_button` | Armor Plate Touch | Inserts body armor plates | Trainer checks tactical plate replenishment timing | Hold armor icon while navigating cover | 130 |
| mobile | `tap_fire` | Manual Fire | Triggers firearm burst | Trainer measures touch screen firing stability | Tap fire burst on mid-range targets | 80 |
| mobile | `virtual_joystick` | Tactical Sprint Stick | 360-degree tactical sprint movement | Trainer evaluates tac-sprint double push cadence | Double push forward for tactical sprint | 50 |
