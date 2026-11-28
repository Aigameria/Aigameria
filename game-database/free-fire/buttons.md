# Free Fire — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Free Fire** (`free-fire`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `crouch_button` | Crouch Shot | Lowers player stance | Trainer evaluates crouch-headshot combo timing | Crouch -> drag shot -> stand up | 95 |
| mobile | `gloo_wall` | Gloo Wall Button | Instantly drops protective ice barrier in front of player | Trainer evaluates Gloo Wall reaction speed when taking unexpected fire (<180ms) | Take hit -> instant Gloo Wall tap -> crouch | 80 |
| mobile | `tap_fire` | One-Tap Headshot Drag | Fires weapon with auto-aim drag feature | Trainer measures upward thumb swipe velocity for one-tap headshots | Swipe fire button rapidly upward toward enemy head | 75 |
| mobile | `virtual_joystick` | Movement Pad | Controls character movement and sprint | Trainer tests quick rotation transitions | Drag pad for instant 180 retreat | 60 |
