# Baldur's Gate 3 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Baldur's Gate 3** (`baldur-s-gate-3`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `cross` | Cross (X) | Confirm selection, interact with object/NPC, or initiate action. | Press to select targeted objects; held input triggers search area ping around the active character. | Used to select active spell targets or execute physical melee attacks during combat turns. | 100 |
| ps5 | `square` | Square | Open context menu for selected target or items. | Triggers pop-up menu for options like Examine, Pick Up, Throw, or Send to Camp. | Access item options during exploration or turn-based actions without consuming standard action resource. | 150 |
| ps5 | `triangle` | Triangle | End current active turn in combat or skip dialogue. | Hold down to skip cutscene lines; short press signals turn completion in combat. | Finalize character turn after all action and bonus action points are spent. | 300 |
| ps5 | `circle` | Circle | Cancel action, back out of menu, or toggle stealth mode. | Cancels active spell cast target indicator or backs out of container view. | Hold to enter group stealth mode immediately before initiating a surprise round ambush. | 120 |
| ps5 | `r2` | R2 Trigger | Open action wheel / radial menu. | Opens primary action, spell, and item wheel for quick selection during turn. | Allows rapid toggling between Class Actions, Spells, Items, and Passives. | 100 |
| ps5 | `l2` | L2 Trigger | Open party management menu / active character selection. | Displays party sidebar to switch active controlled character or group/ungroup party members. | Used to select specific companions for skill checks or stealth placement. | 100 |
| ps5 | `r1` | R1 Bumper | Cycle radial menu tabs right / Next target selection. | Navigates between spell level tabs or targets next enemy in combat view. | Cycles through available targets rapidly during multi-target spells like Magic Missile. | 80 |
| ps5 | `l1` | L1 Bumper | Cycle radial menu tabs left / Previous target selection. | Navigates backward through character sheet tabs or radial pages. | Quickly selects previous combat entity in initiative order. | 80 |
| ps5 | `dpad_up` | D-Pad Up | Initiate Jump action / Toggle Torch. | Press to enter jump trajectory mode; hold to equip main-hand light source. | Sets up traversal jumps over obstacles or vertical repositioning during tactical combat. | 150 |
| ps5 | `dpad_down` | D-Pad Down | Toggle Crouch / Stealth mode. | Toggles individual character stealth view, highlighting enemy sight cones in red. | Prepares character for sneaking into pickpocket range or stealth attacks. | 120 |
| xbox | `a_button` | A Button | Confirm selection, interact with environment/NPCs. | Interacts with highlighted object; hold down to trigger area scan ping. | Confirms target position for ranged attacks or environmental manipulations. | 100 |
| xbox | `y_button` | Y Button | End Turn / Skip Dialogue. | Short press skips dialogue sequence; hold press ends current turn in combat. | Finishes turn flow once actions and movement points are spent. | 300 |
| pc | `key_i` | I Key | Open Active Character Inventory. | Opens inventory grid view to manage equipables, potions, scrolls, and quest items. | Used to quickly consume potions or swap weapons mid-encounter. | 50 |
| pc | `key_space` | Spacebar | End Turn / Skip Dialogue. | Skips active voice line in conversation or ends turn during combat initiative. | Used continuously to fast-forward low-threat enemy turns or conversation sequences. | 50 |
| pc | `key_c` | C Key | Toggle Crouch (Stealth). | Forces character into stealth mode showing red vision cones of enemies. | Activates Rogue Cunning Action Hide or sets up pre-combat stealth attacks. | 50 |
| pc | `key_z` | Z Key | Initiate Jump Action. | Selects Jump action and previews jump distance arc based on Strength attribute. | Allows high-strength martial builds to gap-close high ground distance rapidly. | 50 |
| pc | `key_tab` | Tab Key | Open Party View Inventory & Character Sheets. | Displays all four party member inventories side-by-side for item management. | Facilitates rapid item distribution between party members without opening individual menus. | 50 |
| pc | `key_shift` | Left Shift Key | Display Enemy Vision Cones. | Holds down to render red sight line cones for all active NPCs and guards in line-of-sight. | Crucial for pathing around guards during stealth infiltrations and pickpocketing setup. | 50 |
| ps5 | `l3` | L3 Click | Tactical sprint, boost, or camera reset. | Verifies stick deflection combined with click threshold. | Initiates slide-cancels and high-velocity positional rotations. | 95 |
