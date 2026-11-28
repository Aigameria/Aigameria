# Among Us — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Among Us** (`among-us`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_cross` | Cross (X) | Interact with tasks or use the 'Use' button on-screen. | Triggers task interface immediately upon proximity to a highlight. | Used to quickly start a task after moving into position. | 100 |
| ps5 | `ps5_square` | Square | Report a dead body found on the floor. | Instantly initiates the meeting transition screen. | Used immediately after discovering a body to prevent self-report suspicion. | 150 |
| ps5 | `ps5_circle` | Circle | Perform a kill as an Impostor. | Executes the kill animation if within range of a crewmate. | Often followed by a quick vent or sabotage to escape. | 80 |
| ps5 | `ps5_triangle` | Triangle | Open the mini-map to view tasks or locations. | Toggles the map overlay on and off. | Used while moving to optimize pathing between tasks. | 120 |
| xbox | `xbox_a` | A Button | Interact with objects and complete tasks. | Confirms selection within task mini-games. | Primary interaction button for all crewmate activities. | 100 |
| xbox | `xbox_x` | X Button | Report a body to call an emergency meeting. | Interrupts current movement to start the voting phase. | Critical for stopping the clock when an Impostor is spotted. | 150 |
| xbox | `xbox_b` | B Button | Kill action for Impostors. | Checks kill distance and executes if valid. | Used in 'stack kills' where multiple players are on one spot. | 80 |
| xbox | `xbox_y` | Y Button | Toggle the map view. | Displays task icons and player location. | Essential for navigating complex maps like The Airship. | 120 |
| pc | `pc_e` | E / Space | Use or Interact with tasks and vents. | Opens the task UI or enters/exits a vent. | Used by Impostors to quickly enter a vent after a kill. | 50 |
| pc | `pc_q` | Q | Kill command for Impostors. | Triggers the kill cooldown and removes a crewmate. | The standard key for high-speed Impostor gameplay. | 50 |
| pc | `pc_r` | R | Report a body. | Calls the meeting UI. | Used to report bodies from a distance as soon as the button lights up. | 50 |
| pc | `pc_tab` | Tab | Open Map. | Shows task locations and room names. | Kept open briefly to check for sabotage locations. | 50 |
| pc | `pc_wasd` | W/A/S/D | Character movement. | Moves the player avatar across the map. | Used for 'jiggling' to show friendliness or suspicion. | 10 |
| mobile | `mobile_joystick` | Virtual Joystick | Drag to move the character. | Analog movement control for precise positioning. | Used to navigate around obstacles and other players. | 20 |
| mobile | `mobile_use` | Use Button (UI) | Tap to interact with tasks. | Context-sensitive tap for task completion. | Primary interaction for touch-screen users. | 100 |
| mobile | `mobile_kill` | Kill Button (UI) | Tap to kill a crewmate. | Activates when an Impostor is in range of a target. | Requires quick thumb reaction during chases. | 100 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Among Us. | Verifies rapid input timing (100-150ms window) for responsive execution in Among Us. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
