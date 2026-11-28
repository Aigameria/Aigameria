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
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Call of Duty: Mobile. | Verifies rapid input timing (100-150ms window) for responsive execution in Call of Duty: Mobile. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
| ps5 | `square` | Square ([]) | Primary attack, reload, or secondary interact. | Monitors tap vs hold activation state and trigger registration. | Combo link into heavy attack or immediate follow-up stance. | 115 |
| ps5 | `triangle` | Triangle (/\) | Heavy strike, weapon swap, or special ability activation. | Tests reaction windows during high-intensity tactical engagements. | Chains into stance shifts or ultimate finisher sequences. | 140 |
| ps5 | `l1` | L1 Bumper | Aim down sights, tactical block, or ability slot 1. | Sustained hold latency check with quick-release tracking. | Buffered during movement transitions for instant activation. | 110 |
| ps5 | `r1` | R1 Bumper | Light attack, fire mode swap, or grenade throw. | Verifies quick tap actuation and trigger return response. | Interleaved with primary attacks for maximum damage per second. | 110 |
| ps5 | `l2` | L2 Trigger | Precision aiming, parry timing, or secondary fire. | Analog trigger depth profiling from initial pull to bottom-out. | Synchronized with R2 for recoil control and pre-aiming corners. | 125 |
| ps5 | `r2` | R2 Trigger | Primary fire, heavy slash, or throttle acceleration. | Dynamic trigger pull latency and rapid-tap burst verification. | Lead-in for primary offensive chains and sustained bursts. | 120 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
| ps5 | `r3` | R3 Click | Melee strike, target lock-on, or zoom toggle. | Thumbstick click responsiveness under directional pressure. | Crucial for panic-melee encounters and rapid target snapping. | 90 |
| xbox | `a` | A Button | Jump, vault, or primary accept in Call of Duty: Mobile. | Measures Xbox tactile face button actuation latency. | Chained into bunny-hops and traversal momentum preservation. | 120 |
