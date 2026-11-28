# Clash Royale — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Clash Royale** (`clash-royale`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `touch_tap_card` | Tap Card | Selects a card from the current hand of four available units or spells. | Detects immediate selection state change in the UI overlay. | Used to initiate a quick cycle or prepare a reactive defense against bridge spam. | 50 |
| mobile | `touch_drag_deploy` | Drag and Drop | Positions a unit or spell precisely on the arena grid for deployment. | Verifies coordinate accuracy and tile-snapping logic for unit placement. | Essential for precise kiting or pulling heavy hitters like the P.E.K.K.A. | 150 |
| pc | `mouse_left_click` | Left Click | Selects and deploys cards when playing via official PC emulators. | Measures click-to-deployment latency in the arena environment. | Allows for rapid-fire spell placement during high-intensity overtime. | 30 |
| pc | `key_1` | Key 1 | Selects the leftmost card in the player's active hand. | Checks hotkey mapping responsiveness for competitive play. | Part of a 1-2-3-4 hotkey sequence for rapid cycle decks. | 20 |
| ps5 | `ps5_cross` | Cross (X) | Confirms card selection or menu navigation in console-mapped versions. | Validates haptic feedback triggers upon successful card deployment. | Used in conjunction with the D-pad for lane selection. | 100 |
| ps5 | `ps5_circle` | Circle | Cancels the current card selection to prevent accidental elixir waste. | Ensures the selection highlight returns to the neutral state immediately. | Critical for baiting out opponent spells before committing to a push. | 80 |
| xbox | `xbox_a` | Button A | Deploys the currently highlighted card to the arena. | Tests the input buffer for simultaneous unit spawns. | Primary action button for executing a 'Tank and Support' push. | 90 |
| xbox | `xbox_lb` | Left Bumper | Opens the Emote and Quick Chat menu during a match. | Verifies the UI overlay does not obstruct the elixir bar. | Used for psychological pressure or 'BMing' after a successful defense. | 120 |
| mobile | `touch_double_tap` | Double Tap | Quickly deploys a card at the default bridge position if selected. | Monitors for accidental double-deployments of high-cost units. | Useful for emergency defensive placements like a last-second Cannon. | 200 |
| pc | `key_esc` | Escape | Brings up the options menu or exits the current replay. | Checks for clean state transitions between the arena and the menu. | Used to quickly concede in a lost match to save time. | 60 |
| ps5 | `ps5_r1` | R1 | Cycles through the available emote pages. | Tests the scrolling speed of the emote carousel. | Allows quick access to specific reactions during gameplay lulls. | 110 |
| xbox | `xbox_dpad_up` | D-Pad Up | Moves the deployment cursor toward the opponent's King Tower. | Verifies the cursor movement speed across the arena grid. | Necessary for deep spell placements like Rocket or Fireball. | 70 |
| mobile | `touch_long_press` | Long Press | Displays detailed stats (HP, Damage, Targets) for a card in hand. | Ensures the tooltip pop-up is legible and accurate. | Used by beginners to check unit interactions mid-battle. | 500 |
| ps5 | `ps5_l2` | L2 | Toggles the visibility of unit health bars. | Checks the rendering toggle for performance drops. | Helps in identifying which unit is being targeted by the tower. | 40 |
| pc | `key_space` | Spacebar | Activates the Hero Ability if a Champion is on the field. | Validates the cooldown timer sync between client and server. | Critical for timing the Archer Queen's Cloak or Skeleton King's Soul Summon. | 30 |
| xbox | `xbox_view_button` | View Button | Shows the current match stats and elixir lead (in replays). | Ensures the data overlay is updated in real-time. | Used for post-match analysis of elixir management. | 150 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Clash Royale. | Verifies rapid input timing (100-150ms window) for responsive execution in Clash Royale. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
