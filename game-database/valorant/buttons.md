# Valorant — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Valorant** (`valorant`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `c` | Purchased Ability 2 | Deploys trap, wall, or secondary utility | Trainer verifies site lockdown anchor placement | Pre-round anchor setup | 200 |
| pc | `ctrl` | Crouch | Reduces spread and drops head hitbox | Trainer checks anti-headshot crouch timing during rifle commitments | Tap ctrl during bullet 3 of spray | 120 |
| pc | `e` | Signature Ability | Casts agent core signature skill (e.g. Dash, Heal, Smoke) | Trainer evaluates ability pre-aim coordinate placement | Cast ability -> instant weapon draw | 130 |
| pc | `mouse1` | Primary Fire | Rifle fire or shotgun burst | Trainer measures 2-bullet burst accuracy and crosshair recoil recovery | Two-tap burst -> counter-strafe reset | 95 |
| pc | `mouse2` | Alt Fire / ADS Scope | ADS zoom or secondary shotgun burst | Trainer measures zoom ADS delay vs hip-fire accuracy threshold | Quick zoom peek | 110 |
| pc | `q` | Purchased Ability 1 | Deploys primary utility or flash | Trainer measures flash pop timing before corner swing | Deploy flash -> swing on pop | 150 |
| pc | `r` | Reload | Reloads active firearm | Trainer verifies cover security before reload commitment | Step into cover -> reload | 180 |
| pc | `shift` | Walk (Silent) | Completely eliminates walking footstep sounds | Trainer tests audio perimeter awareness while clearing corners | Hold shift when entering site choke |  |
| pc | `space` | Jump | Standard jump and rope detach | Trainer evaluates silent ledge drops and air-strafe trajectories | Air strafe around corner | 80 |
| pc | `x` | Ultimate Ability | Activates game-changing ultimate | Trainer checks round economy impact and site execution timing | Coordinate with team execute | 250 |
