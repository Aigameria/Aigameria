# Diablo IV — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Diablo IV** (`diablo-4`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_cross` | Cross (X) | Interact with objects, pick up loot, or execute the Basic Skill assigned to the primary slot. | Verify immediate interaction with environmental triggers and loot proximity detection. | Used to initiate resource generation before transitioning into a Core Skill spender. | 100 |
| ps5 | `ps5_square` | Square | Execute the Core Skill or secondary combat ability assigned to this slot. | Measure animation startup frames for resource-spending attacks. | Follows a Basic Skill to maximize damage output during Vulnerable windows. | 150 |
| ps5 | `ps5_circle` | Circle | Execute the third assigned skill, typically a defensive or utility ability. | Check for frame-perfect activation of defensive barriers or crowd control. | Used reactively to mitigate incoming damage during boss telegraphs. | 80 |
| ps5 | `ps5_triangle` | Triangle | Execute the fourth assigned skill, often a high-cooldown or mobility power. | Verify cooldown UI synchronization upon successful activation. | Often the finisher or the setup for a massive Area of Effect (AoE) burst. | 120 |
| ps5 | `ps5_r1` | R1 | Execute the fifth assigned skill slot. | Test input buffering when pressed during other skill animations. | Integrated into the rotation for maintaining class-specific buffs. | 100 |
| ps5 | `ps5_l1` | L1 | Consume a Healing Potion to restore a portion of Life immediately. | Verify instant health bar increment and potion charge decrement. | Essential for survival when health drops below the 'Healthy' threshold (80%). | 50 |
| ps5 | `ps5_r2` | R2 | Perform an Evade maneuver to dash a short distance and avoid attacks. | Test invulnerability frames (i-frames) and distance traveled. | Used to cancel long recovery animations of heavy attacks. | 60 |
| ps5 | `ps5_l2` | L2 | Execute the sixth assigned skill, usually the Ultimate ability. | Confirm screen-shake and visual effects trigger upon activation. | The centerpiece of a build's burst phase, usually saved for Elites or Bosses. | 200 |
| xbox | `xbox_a` | A Button | Primary interaction and Basic Skill execution. | Ensure low-latency response for resource generation attacks. | Spammed to build Essence, Fury, or Mana for higher-tier skills. | 100 |
| xbox | `xbox_b` | B Button | Evade dash to reposition or dodge incoming projectiles. | Measure the dash cooldown reset speed on the UI. | Repositioning tool to maintain distance for ranged builds. | 60 |
| pc | `pc_lmb` | Left Mouse Button | Move to location and use Basic Skill on targeted enemies. | Verify pathfinding accuracy and click-to-move responsiveness. | The foundational input for all movement and initial combat engagement. | 30 |
| pc | `pc_rmb` | Right Mouse Button | Use Core Skill on the cursor's current target or direction. | Check for skill targeting precision and projectile trajectory. | The primary damage dealer in most endgame character builds. | 40 |
| pc | `pc_space` | Spacebar | Evade in the direction of the mouse cursor. | Test the responsiveness of directional dodging relative to mouse position. | Crucial for escaping ground-based 'telegraph' effects from bosses. | 50 |
| pc | `pc_q` | Q Key | Drink a Healing Potion. | Ensure the potion is used even while other keys are held down. | Panic button for immediate recovery during high-density combat. | 40 |
| pc | `pc_1` | 1 Key | Activate the first skill on the action bar. | Verify keybind mapping and skill activation speed. | Typically mapped to a defensive or crowd-control skill. | 70 |
| pc | `pc_tab` | Tab | Toggle the Map and Quest Log overlay. | Check for UI transition speed and map rendering. | Used for navigation between objectives in the open world. | 150 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Diablo IV. | Verifies rapid input timing (100-150ms window) for responsive execution in Diablo IV. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
