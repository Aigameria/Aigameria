# God of War — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **God of War** (`god-of-war`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `circle` | Interact / Stun Grab | Performs brutal R3/Circle finisher on fully stunned enemies | Trainer monitors enemy stun bar fill rate | Fill stun bar -> press circle for instant kill | 90 |
| ps5 | `cross` | Dodge / Roll | Quick step on tap; double tap for evasive roll | Trainer checks red-ring attack dodge timing (unblockable strikes) | Double tap cross to roll clear of red-ring slam | 95 |
| ps5 | `l1` | Block / Shield Parry | Raises Guardian Shield; tap before impact for perfect parry | Trainer evaluates 120ms parry window against yellow-ring attacks | Tap L1 right before strike impacts shield | 120 |
| ps5 | `l2` | Aim Axe Throw | Aims Leviathan Axe for ranged throw at weak points or realm bells | Trainer checks reticle tracking on blue Nornir bell targets | Aim L2 -> throw R1/R2 -> press triangle to recall | 100 |
| ps5 | `l3_r3` | Spartan Rage | Activates invincible Spartan Rage mode with health regeneration | Trainer tests Spartan Rage pop as an emergency interrupt when hit | Press L3+R3 immediately upon taking heavy stagger | 60 |
| ps5 | `r1` | Light Attack | Fast Leviathan Axe or Blades of Chaos sweep | Trainer checks combo string timing and stun bar accumulation | R1 -> R1 -> R1 combo | 90 |
| ps5 | `r2` | Heavy Attack / Cleave | High stagger overhead cleave or crowd-clearing smash | Trainer measures charge cleave windup against enemy hyper-armor | Hold R2 for execution cleave | 130 |
| ps5 | `triangle` | Recall Axe / Weapon Element | Recalls thrown Leviathan Axe to Kratos's hand; catches hit enemies on return path | Trainer calculates axe return trajectory for back-hit damage | Position enemy between Kratos and lodged axe -> recall | 85 |
| xbox | `a` | Dodge / Roll | Quick step on tap; double tap for evasive roll | Trainer checks red-ring attack dodge timing (unblockable strikes) | Double tap cross to roll clear of red-ring slam | 95 |
| xbox | `b` | Interact / Stun Grab | Performs brutal R3/Circle finisher on fully stunned enemies | Trainer monitors enemy stun bar fill rate | Fill stun bar -> press circle for instant kill | 90 |
| xbox | `l3_r3` | Spartan Rage | Activates invincible Spartan Rage mode with health regeneration | Trainer tests Spartan Rage pop as an emergency interrupt when hit | Press L3+R3 immediately upon taking heavy stagger | 60 |
| xbox | `lb` | Block / Shield Parry | Raises Guardian Shield; tap before impact for perfect parry | Trainer evaluates 120ms parry window against yellow-ring attacks | Tap L1 right before strike impacts shield | 120 |
| xbox | `lt` | Aim Axe Throw | Aims Leviathan Axe for ranged throw at weak points or realm bells | Trainer checks reticle tracking on blue Nornir bell targets | Aim L2 -> throw R1/R2 -> press triangle to recall | 100 |
| xbox | `rb` | Light Attack | Fast Leviathan Axe or Blades of Chaos sweep | Trainer checks combo string timing and stun bar accumulation | R1 -> R1 -> R1 combo | 90 |
| xbox | `rt` | Heavy Attack / Cleave | High stagger overhead cleave or crowd-clearing smash | Trainer measures charge cleave windup against enemy hyper-armor | Hold R2 for execution cleave | 130 |
| xbox | `y` | Recall Axe / Weapon Element | Recalls thrown Leviathan Axe to Kratos's hand; catches hit enemies on return path | Trainer calculates axe return trajectory for back-hit damage | Position enemy between Kratos and lodged axe -> recall | 85 |
