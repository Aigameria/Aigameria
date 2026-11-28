# Warzone Mobile — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Warzone Mobile** (`wz-mobile`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `ads_button` | ADS Optic | Engages weapon optic | Trainer verifies center-point alignment before touch | Pre-aim target -> press ADS | 95 |
| mobile | `crouch_button` | Slide Cancel Touch | Initiates slide and cancels for speed boost | Trainer tracks touch screen slide cancel cadence | Slide icon -> jump icon in 200ms | 110 |
| mobile | `plate_button` | Armor Plate Touch | Inserts body armor plates | Trainer checks tactical plate replenishment timing | Hold armor icon while navigating cover | 130 |
| mobile | `tap_fire` | Manual Fire | Triggers firearm burst | Trainer measures touch screen firing stability | Tap fire burst on mid-range targets | 80 |
| mobile | `virtual_joystick` | Tactical Sprint Stick | 360-degree tactical sprint movement | Trainer evaluates tac-sprint double push cadence | Double push forward for tactical sprint | 50 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Warzone Mobile. | Verifies rapid input timing (100-150ms window) for responsive execution in Warzone Mobile. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
| ps5 | `square` | Square ([]) | Primary attack, reload, or secondary interact. | Monitors tap vs hold activation state and trigger registration. | Combo link into heavy attack or immediate follow-up stance. | 115 |
| ps5 | `triangle` | Triangle (/\) | Heavy strike, weapon swap, or special ability activation. | Tests reaction windows during high-intensity tactical engagements. | Chains into stance shifts or ultimate finisher sequences. | 140 |
| ps5 | `l1` | L1 Bumper | Aim down sights, tactical block, or ability slot 1. | Sustained hold latency check with quick-release tracking. | Buffered during movement transitions for instant activation. | 110 |
| ps5 | `r1` | R1 Bumper | Light attack, fire mode swap, or grenade throw. | Verifies quick tap actuation and trigger return response. | Interleaved with primary attacks for maximum damage per second. | 110 |
| ps5 | `l2` | L2 Trigger | Precision aiming, parry timing, or secondary fire. | Analog trigger depth profiling from initial pull to bottom-out. | Synchronized with R2 for recoil control and pre-aiming corners. | 125 |
| ps5 | `r2` | R2 Trigger | Primary fire, heavy slash, or throttle acceleration. | Dynamic trigger pull latency and rapid-tap burst verification. | Lead-in for primary offensive chains and sustained bursts. | 120 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
| ps5 | `r3` | R3 Click | Melee strike, target lock-on, or zoom toggle. | Thumbstick click responsiveness under directional pressure. | Crucial for panic-melee encounters and rapid target snapping. | 90 |
| xbox | `a` | A Button | Jump, vault, or primary accept in Warzone Mobile. | Measures Xbox tactile face button actuation latency. | Chained into bunny-hops and traversal momentum preservation. | 120 |
| xbox | `b` | B Button | Dodge roll, slide, or tactical drop. | Evaluates evasion release timing under pressure. | Cancels active animation windups into immediate safe recovery. | 130 |
| xbox | `x` | X Button | Reload, primary action, or quick strike. | Evaluates tap consistency and input queueing. | Buffered during weapon transitions for zero downtime. | 115 |
