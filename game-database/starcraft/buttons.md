# StarCraft II — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **StarCraft II** (`starcraft`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `1` | Control Group 1 (Main Army) | Selects bound primary army units | Trainer measures hotkey switching APM (actions per minute) | Select group 1 -> reposition front line | 40 |
| pc | `2` | Control Group 2 (Spellcasters) | Selects high-value casters (High Templar, Infestor, Ghost) | Trainer tests EMP, Storm, and Fungal Growth micro execution | Select group 2 -> Storm enemy clump -> group 1 pull back | 65 |
| pc | `4` | Control Group 4 (Production) | Selects all Town Halls / Barracks / Gateways / Hatcheries | Trainer measures macro production cycle cadence without looking away from combat | Tap 4 -> queue workers/army -> back to fight | 55 |
| pc | `a` | Attack Move | Orders selected army units to attack all hostile targets along path | Trainer monitors concaves and stutter-step kiting frequency | Move backwards -> A-click ground -> move backwards | 75 |
| pc | `h` | Hold Position | Prevents units from pursuing retreating enemies out of formation | Trainer evaluates choke-point wall hold discipline | Zealot hold position in wall gap | 50 |
| pc | `s` | Stop Command | Halts unit movement and locks firing on nearest target | Trainer checks siege tank and lurker positioning holds | Hold position against incoming banelings | 60 |
