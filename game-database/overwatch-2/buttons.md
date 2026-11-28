# Overwatch 2 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Overwatch 2** (`overwatch-2`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `e` | Tactical Ability / Cooldown 2 | Deploys hero utility, projectile deflect, grenade, or heal | Trainer measures cooldown efficiency and enemy ability interception | Deflect incoming ultimate burst | 140 |
| pc | `mouse1` | Primary Fire | Fires hero primary weapon or projectile stream | Trainer measures tracking smoothness and projectile lead prediction | Crosshair tracking compensation | 85 |
| pc | `mouse2` | Secondary Fire / Alt Mode | Fires alternate weapon mode, charge shot, or barrier | Trainer evaluates charge release timing for maximum burst damage | Charge up -> snap release | 120 |
| pc | `q` | Ultimate Ability | Triggers game-altering team fight ultimate | Trainer tracks ultimate charge economy and combo synergy with teammates | Track enemy defensive cooldowns before Q | 250 |
| pc | `r` | Reload | Reloads weapon battery or clip | Trainer monitors reload safety window behind tank shields | Reload behind cover | 160 |
| pc | `shift` | Movement Ability / Cooldown 1 | Dashes, teleports, grapples, or activates speed boost | Trainer tracks escape path geometry and engagement reset | Engage -> burst -> shift escape | 100 |
| pc | `space` | Jump / Glide / Wall Climb | Jumps or initiates vertical hero passives | Trainer verifies vertical pathing and high-ground retake paths | Wall climb -> drop attack | 90 |
| pc | `v` | Quick Melee | Delivers 30-40 damage instant melee strike | Trainer tests animation canceling last shot into quick melee finisher | Shoot -> V instant cancel | 60 |
