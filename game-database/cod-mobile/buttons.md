# Call of Duty: Mobile — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Call of Duty: Mobile** (`cod-mobile`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `ads_button` | One-Tap ADS / Scope | Opens weapon scope instantly or fires upon ADS completion | Trainer checks quick-scope transition latency on sniper rifles | Tap ADS -> align crosshair -> release to fire | 110 |
| mobile | `crouch_button` | Slide / Crouch Button | Initiates high-speed slide when pressed while moving | Trainer measures slide-to-jump touch sequence latency | Tap slide -> tap jump within 150ms for momentum hop | 120 |
| mobile | `gyroscope` | Gyroscope Sensor Aim | Uses physical device tilt for micro-aim adjustments | Trainer measures degrees/second angular tilt precision on long range targets | Tilt device gently downward during burst fire | 20 |
| mobile | `jump_button` | Jump Button | Jumps or climbs over low cover | Trainer tests jump peek elevation around choke points | Jump while sliding past doorway | 90 |
| mobile | `reload_button` | Reload Button | Reloads current weapon clip | Trainer monitors reload initiation during tactical retreats | Swipe to cover -> tap reload | 140 |
| mobile | `tap_fire` | Right Fire Button | Fires weapon while allowing right thumb aim adjustment | Trainer evaluates touch aim tracking while holding fire button | Press and swipe down to control recoil pattern | 80 |
| mobile | `virtual_joystick` | Movement Joystick | Controls 360 degree player movement on touch glass | Trainer detects joystick deadzone and sprint lock boundary | Drag joystick past outer threshold for auto-sprint | 50 |
