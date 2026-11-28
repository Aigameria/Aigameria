# Minecraft — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Minecraft** (`minecraft`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `ctrl` | Sprint | Initiates sprint with increased hunger drain | Trainer measures sprint-jump momentum pacing for 3-block and 4-block parkour | Sprint -> jump at block edge | 110 |
| pc | `e` | Inventory | Opens 36-slot player inventory and crafting grid | Trainer measures hotbar organization and quick-crafting speed | Shift-click to quick-transfer stacks | 50 |
| pc | `f` | Swap Off-Hand | Swaps item between main hand and off-hand slot (e.g. Shield, Totem, Torches) | Trainer monitors Totem of Undying off-hand readiness in hardcore combat | Keep Totem or Shield in off-hand | 40 |
| pc | `mouse1` | Mine / Attack | Breaks blocks or strikes hostile mobs with weapon | Trainer measures 1.9 combat cooldown sweep cadence for maximum DPS | Wait for sweep meter charge (0.6s) -> strike | 80 |
| pc | `mouse2` | Place / Use Item / Shield | Places held block, consumes food, or raises shield | Trainer tests shield raise reaction against skeleton arrows and creeper blasts | Raise shield before arrow impact | 90 |
| pc | `shift` | Sneak / Safe Walk | Prevents falling off block edges and hides player nametag | Trainer checks edge-placement bridge speed while toggling sneak | Hold shift -> place block on outer edge -> release | 60 |
| pc | `space` | Jump / Critical Hit | Jumps terrain or time falling attack for 150% critical damage | Trainer measures jump apex descent attack window for critical strikes | Jump -> strike enemy while descending | 100 |
