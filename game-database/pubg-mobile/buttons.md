# PUBG Mobile — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **PUBG Mobile** (`pubg-mobile`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `peek_left` | Lean Left Button | Leans operator left from behind trees or rocks | Trainer monitors head-only exposure duration during sniper peeks | Tap lean left -> fire -> tap again to unpeek | 100 |
| mobile | `peek_right` | Lean Right Button | Leans operator right from cover | Trainer evaluates lean-fire reaction time | Tap lean right -> instant ADS burst | 100 |
| mobile | `scope_button` | Scope Toggle | Opens 3x/4x/6x optic | Trainer checks scope adjust slider calibration | Tap scope -> adjust 6x down to 3x for spray | 120 |
| mobile | `tap_fire` | Left Fire Button | Dedicated claw index finger fire button | Trainer measures 4-finger claw grip stability during spray | Hold left fire with index finger; aim with right thumb | 70 |
| mobile | `virtual_joystick` | Sprint Joystick | Player locomotive control | Trainer checks sprint lock engagement speed | Swipe forward into lock zone | 50 |
