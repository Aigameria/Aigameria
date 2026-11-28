# Fortnite — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Fortnite** (`fortnite`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `circle` | Switch Mode / Edit | Enters building blueprint mode or edits placed piece | Trainer measures single-tile and double-tile edit confirmation latency | Hold circle -> select tiles -> release to confirm | 75 |
| ps5 | `cross` | Jump | Jumps or deploys glider from launchpads | Trainer evaluates jump fatigue reset timing and side-jump landing | Sprint -> side jump around wall -> catch on floor | 90 |
| ps5 | `l1` | Prev Weapon / Place Roof (Cone) | Cycles inventory left or places pyramidal roof cone | Trainer evaluates cone piece-control traps over enemy ramps | Place cone over opponent to block high ground | 70 |
| ps5 | `l2` | Target / Place Stairs | Aims weapon or builds wooden/brick/metal ramp | Trainer evaluates ramp rush piece order (Ramp + Floor + Wall) | Place ramp -> look down -> floor -> wall | 80 |
| ps5 | `l3` | Sprint / Tactical Sprint | Initiates maximum speed sprint with weapon lowered | Trainer monitors stamina bar conservation during zone rotation | Tac-sprint -> slide -> jump conservation | 110 |
| ps5 | `r1` | Next Weapon / Place Floor | Cycles inventory right or places horizontal floor tile | Trainer tests double-edit floor + cone sequencing | Floor R1 -> Cone L1 -> double edit | 60 |
| ps5 | `r2` | Attack / Place Build Piece | Fires weapon or places targeted building piece (Wall) | Trainer measures turbo-build placement response time (0.05s) | Select wall -> hold R2 -> spin 360 | 50 |
| ps5 | `square` | Reload / Trap / Interact | Reloads weapon, loots chests, or places defensive trap | Trainer monitors reload safety inside fully boxed cover | Box in -> reload all weapons | 140 |
| xbox | `a` | Jump | Jumps or deploys glider from launchpads | Trainer evaluates jump fatigue reset timing and side-jump landing | Sprint -> side jump around wall -> catch on floor | 90 |
| xbox | `b` | Switch Mode / Edit | Enters building blueprint mode or edits placed piece | Trainer measures single-tile and double-tile edit confirmation latency | Hold circle -> select tiles -> release to confirm | 75 |
| xbox | `lb` | Prev Weapon / Place Roof (Cone) | Cycles inventory left or places pyramidal roof cone | Trainer evaluates cone piece-control traps over enemy ramps | Place cone over opponent to block high ground | 70 |
| xbox | `ls` | Sprint / Tactical Sprint | Initiates maximum speed sprint with weapon lowered | Trainer monitors stamina bar conservation during zone rotation | Tac-sprint -> slide -> jump conservation | 110 |
| xbox | `lt` | Target / Place Stairs | Aims weapon or builds wooden/brick/metal ramp | Trainer evaluates ramp rush piece order (Ramp + Floor + Wall) | Place ramp -> look down -> floor -> wall | 80 |
| xbox | `rb` | Next Weapon / Place Floor | Cycles inventory right or places horizontal floor tile | Trainer tests double-edit floor + cone sequencing | Floor R1 -> Cone L1 -> double edit | 60 |
| xbox | `rt` | Attack / Place Build Piece | Fires weapon or places targeted building piece (Wall) | Trainer measures turbo-build placement response time (0.05s) | Select wall -> hold R2 -> spin 360 | 50 |
| xbox | `x` | Reload / Trap / Interact | Reloads weapon, loots chests, or places defensive trap | Trainer monitors reload safety inside fully boxed cover | Box in -> reload all weapons | 140 |
