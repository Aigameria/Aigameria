# PUBG Mobile — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **PUBG Mobile** (`pubg-mobile`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `peek_left` | Lean Left Button | Leans operator left from behind trees or rocks | Trainer monitors head-only exposure duration during sniper peeks | Tap lean left -> fire -> tap again to unpeek | 100 |
| mobile | `peek_right` | Lean Right Button | Leans operator right from cover | Trainer evaluates lean-fire reaction time | Tap lean right -> instant ADS burst | 100 |
| mobile | `scope_button` | Scope Toggle | Opens 3x/4x/6x optic | Trainer checks scope adjust slider calibration | Tap scope -> adjust 6x down to 3x for spray | 120 |
| mobile | `tap_fire` | Left Fire Button | Dedicated claw index finger fire button | Trainer measures 4-finger claw grip stability during spray | Hold left fire with index finger; aim with right thumb | 70 |
| mobile | `virtual_joystick` | Sprint Joystick | Player locomotive control | Trainer checks sprint lock engagement speed | Swipe forward into lock zone | 50 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in PUBG Mobile. | Verifies rapid input timing (100-150ms window) for responsive execution in PUBG Mobile. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
| ps5 | `square` | Square ([]) | Primary attack, reload, or secondary interact. | Monitors tap vs hold activation state and trigger registration. | Combo link into heavy attack or immediate follow-up stance. | 115 |
| ps5 | `triangle` | Triangle (/\) | Heavy strike, weapon swap, or special ability activation. | Tests reaction windows during high-intensity tactical engagements. | Chains into stance shifts or ultimate finisher sequences. | 140 |
| ps5 | `l1` | L1 Bumper | Aim down sights, tactical block, or ability slot 1. | Sustained hold latency check with quick-release tracking. | Buffered during movement transitions for instant activation. | 110 |
| ps5 | `r1` | R1 Bumper | Light attack, fire mode swap, or grenade throw. | Verifies quick tap actuation and trigger return response. | Interleaved with primary attacks for maximum damage per second. | 110 |
| ps5 | `l2` | L2 Trigger | Precision aiming, parry timing, or secondary fire. | Analog trigger depth profiling from initial pull to bottom-out. | Synchronized with R2 for recoil control and pre-aiming corners. | 125 |
| ps5 | `r2` | R2 Trigger | Primary fire, heavy slash, or throttle acceleration. | Dynamic trigger pull latency and rapid-tap burst verification. | Lead-in for primary offensive chains and sustained bursts. | 120 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
| ps5 | `r3` | R3 Click | Melee strike, target lock-on, or zoom toggle. | Thumbstick click responsiveness under directional pressure. | Crucial for panic-melee encounters and rapid target snapping. | 90 |
| xbox | `a` | A Button | Jump, vault, or primary accept in PUBG Mobile. | Measures Xbox tactile face button actuation latency. | Chained into bunny-hops and traversal momentum preservation. | 120 |
| xbox | `b` | B Button | Dodge roll, slide, or tactical drop. | Evaluates evasion release timing under pressure. | Cancels active animation windups into immediate safe recovery. | 130 |
| xbox | `x` | X Button | Reload, primary action, or quick strike. | Evaluates tap consistency and input queueing. | Buffered during weapon transitions for zero downtime. | 115 |
