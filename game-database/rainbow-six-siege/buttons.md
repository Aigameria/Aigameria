# Rainbow Six Siege — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Rainbow Six Siege** (`rainbow-six-siege`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `5` | Observation Drone / Cameras | Enters drone control or camera feed | Trainer measures drone info gathering speed before operator push | Drone check -> exit -> push | 120 |
| pc | `c` | Crouch | Toggles crouch stance for low angle clearing | Trainer tests crouch-walking audio discipline on reinforced floors | Slow crouch clearance | 130 |
| pc | `e` | Lean Right | Tilts operator torso and head right around cover | Trainer evaluates right-hand peek advantage geometry | E peek -> pre-fire -> reset | 90 |
| pc | `g` | Secondary Gadget | Deploys frag grenade, flash, smoke, or breach charge | Trainer checks grenade cook timing (3s) before room clearance | Cook grenade -> toss through drone hole | 180 |
| pc | `middle_mouse` | Unique Operator Gadget | Activates hard breach, EMP, stim pistol, or gadget scanner | Trainer evaluates gadget placement on soft vs reinforced walls | Deploy hard breach on reinforcement | 200 |
| pc | `mouse1` | Primary Fire | Fires weapon in semi, burst, or full-auto | Trainer measures first-shot recoil kick compensation on 1x/2.5x optics | Snap to head height -> burst | 80 |
| pc | `mouse2` | Aim Down Sights (ADS) | Raises weapon optic for pinpoint precision | Trainer tests quick-ADS transition while leaning around barricades | Lean -> ADS -> peek | 110 |
| pc | `q` | Lean Left | Tilts operator torso and head left around cover | Trainer detects quick-lean peek timing (Q-E jiggle) without exposing torso | Q peek -> fire -> un-lean | 90 |
| pc | `space` | Vault / Rappel | Vaults window frames, deployable shields, or scales exterior walls | Trainer checks inverted rappel entry angles | Rappel swing breach | 150 |
