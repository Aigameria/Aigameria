# Uncharted 4 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Uncharted 4** (`uncharted-4`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `circle` | Roll / Take Cover | Snaps to low/high cover or rolls away from grenades | Trainer evaluates cover transition timing under heavy sniper fire | Roll from cover to cover | 90 |
| ps5 | `l1` | Grappling Hook | Throws grappling hook to swing across ravines or drop on enemies | Trainer measures swing momentum and mid-air takedown trajectory | L1 swing -> time release at peak -> drop takedown | 110 |
| ps5 | `l2` | Aim Weapon | Precision crosshair zoom | Trainer checks recoil stability while moving | Snap aim to target | 100 |
| ps5 | `r2` | Fire / Blind Fire | Fires weapon from shoulder or blind-fires from cover without exposing head | Trainer tests blind fire suppression against rushing shotgunners | Stay behind wall -> hold R2 blind fire | 85 |
| ps5 | `square` | Melee Strike | Hand-to-hand combat punch combo | Trainer evaluates dynamic environmental melee takedowns | Punch enemy near wall for environmental smash | 95 |
| xbox | `b` | Roll / Take Cover | Snaps to low/high cover or rolls away from grenades | Trainer evaluates cover transition timing under heavy sniper fire | Roll from cover to cover | 90 |
| xbox | `lb` | Grappling Hook | Throws grappling hook to swing across ravines or drop on enemies | Trainer measures swing momentum and mid-air takedown trajectory | L1 swing -> time release at peak -> drop takedown | 110 |
| xbox | `lt` | Aim Weapon | Precision crosshair zoom | Trainer checks recoil stability while moving | Snap aim to target | 100 |
| xbox | `rt` | Fire / Blind Fire | Fires weapon from shoulder or blind-fires from cover without exposing head | Trainer tests blind fire suppression against rushing shotgunners | Stay behind wall -> hold R2 blind fire | 85 |
| xbox | `x` | Melee Strike | Hand-to-hand combat punch combo | Trainer evaluates dynamic environmental melee takedowns | Punch enemy near wall for environmental smash | 95 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Uncharted 4. | Verifies rapid input timing (100-150ms window) for responsive execution in Uncharted 4. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `triangle` | Triangle (/\) | Heavy strike, weapon swap, or special ability activation. | Tests reaction windows during high-intensity tactical engagements. | Chains into stance shifts or ultimate finisher sequences. | 140 |
| ps5 | `r1` | R1 Bumper | Light attack, fire mode swap, or grenade throw. | Verifies quick tap actuation and trigger return response. | Interleaved with primary attacks for maximum damage per second. | 110 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
| ps5 | `r3` | R3 Click | Melee strike, target lock-on, or zoom toggle. | Thumbstick click responsiveness under directional pressure. | Crucial for panic-melee encounters and rapid target snapping. | 90 |
| xbox | `a` | A Button | Jump, vault, or primary accept in Uncharted 4. | Measures Xbox tactile face button actuation latency. | Chained into bunny-hops and traversal momentum preservation. | 120 |
| xbox | `y` | Y Button | Weapon switch, weapon holstering, or ultimate charge. | High-speed toggle registration and double-tap detection. | Fast-swap technique to eliminate weapon draw recovery frames. | 110 |
| pc | `mouse_left` | Left Click | Primary fire or light attack. | Zero-latency optical switch response verification. | Flick-aim clicking and sustained tracking consistency. | 80 |
