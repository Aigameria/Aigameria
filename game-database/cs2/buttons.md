# Counter-Strike 2 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Counter-Strike 2** (`cs2`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `1` | Primary Weapon | Equips primary rifle or sniper | Direct weapon select slot | Instant primary pull | 50 |
| pc | `2` | Secondary Pistol | Equips sidearm pistol | Fast draw sidearm transition during rifle empty state | Pistol swap transition | 60 |
| pc | `3` | Knife / Melee | Equips knife for maximum movement speed (250 units/s) | Trainer confirms knife out during rotations for optimal rotation timing | Knife draw sprint rotation | 40 |
| pc | `4` | Grenade Cycle | Cycles through smoke, flashbang, HE grenade, and molotov | Trainer evaluates direct utility line-up setup speed | Direct utility prime | 80 |
| pc | `ctrl` | Duck / Crouch Strafe | Lowers player hitboxes and stabilizes first-shot accuracy | Trainer verifies crouch-peek timing on mid-distance rifle duels | Release A/D counter-strafe -> tap ctrl -> burst | 110 |
| pc | `e` | Interact / Defuse | Defuses C4 or picks up ground utility/weapons | Trainer measures fake defuse tap (0.1s) to bait peekers | Tap E -> instant 180 snap to angle | 100 |
| pc | `f` | Inspect Weapon | Weapon cosmetic inspect animation | Trainer confirms zero combat penalty during inspect cadence | Inspect cadence check |  |
| pc | `mouse1` | Primary Fire | Semi-auto or full-auto spray pattern | Trainer measures recoil spray compensation and first 5-bullet grouping | Pull mouse down along weapon spray curve | 90 |
| pc | `mouse2` | Secondary Fire / Scope | Toggle AWP/Scout zoom levels or deploy silencer/burst mode | Trainer checks quick-zoom timing before snapshot firing | Tap mouse2 once -> stabilize -> mouse1 | 120 |
| pc | `q` | Quick Switch | Swaps to previously held weapon or knife | Trainer evaluates AWP reset cadence between shots | Shoot -> Q -> Q -> re-scope | 140 |
| pc | `r` | Reload / Cancel | Initiates magazine swap | Trainer checks ammo conservation threshold; tests weapon quick-switch reload cancel | Press Q twice after ammo count updates | 180 |
| pc | `shift` | Silent Walk | Suppresses footstep audio radius completely | Trainer measures audio circle reduction against radar distance | Hold shift before entering peek angles |  |
| pc | `space` | Jump / Bunnyhop | Standard jump | Trainer detects jump input within 16ms of landing tick for velocity maintenance | Strafe left + mouse left -> jump on contact | 16 |
