# Hearthstone — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Hearthstone** (`hearthstone`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `pc_left_click` | Left Click | Selects a card in hand, targets an enemy, or interacts with board elements. | Verify selection highlight appears within 50ms of click registration. | Used rapidly for APM-heavy decks like Miracle Rogue or Battlegrounds transitions. | 50 |
| pc | `pc_right_click` | Right Click | Cancels a selected card or closes the card inspection view. | Ensure card returns to hand position without being played. | Essential for quickly resetting a mis-targeted spell before the rope burns out. | 40 |
| pc | `pc_space` | Spacebar | Opens a card pack in the pack opening screen. | Triggers the pack burst animation and reveals card backs. | Used for rapid pack opening sessions during new expansion launches. | 100 |
| pc | `pc_esc` | Escape | Opens the options menu or concedes the current match. | Menu overlay should appear instantly, pausing background animations. | Used to quickly exit games when lethal is inevitable to save time. | 30 |
| mobile | `mobile_tap` | Tap | Selects a card or confirms a choice in a Discover mechanic. | Touch registration must align with card hitboxes in the hand. | Primary interaction for all mobile gameplay sequences. | 60 |
| mobile | `mobile_drag` | Drag | Moves a card from the hand to the battlefield to play it. | Card must follow finger path with minimal latency to prevent misplays. | Used to drag minions into specific positions for 'adjacent' buffs. | 80 |
| mobile | `mobile_long_press` | Long Press | Enlarges a card to read its text, keywords, and flavor text. | Tooltip should appear after 500ms of sustained contact. | Critical for checking generated cards or unfamiliar mechanics. | 500 |
| ps5 | `ps5_cross` | Cross (X) | Confirms card selection or targets an enemy minion. | Haptic feedback should trigger upon successful card placement. | Standard confirmation for menu navigation and gameplay. | 100 |
| ps5 | `ps5_circle` | Circle | Cancels the current action or backs out of a sub-menu. | Returns the cursor to the hand or previous menu layer. | Used to deselect a spell if the board state changes. | 100 |
| ps5 | `ps5_square` | Square | Ends the current turn. | Button color on screen changes from green to yellow/red. | Used after all mana is spent and actions are completed. | 150 |
| ps5 | `ps5_triangle` | Triangle | Activates the Hero Power. | Triggers the unique animation for the specific class power. | Often the final action in a turn sequence (e.g., Life Tap). | 120 |
| ps5 | `ps5_l1` | L1 | Cycles left through the card collection or hand. | Smooth scrolling between pages in the collection manager. | Used for rapid deck building and card searching. | 90 |
| ps5 | `ps5_r1` | R1 | Cycles right through the card collection or hand. | Smooth scrolling between pages in the collection manager. | Used for rapid deck building and card searching. | 90 |
| xbox | `xbox_a` | A Button | Selects and plays cards or interacts with the UI. | Visual feedback on the card border when pressed. | Primary interaction button for Xbox controller users. | 100 |
| xbox | `xbox_b` | B Button | Cancels the current selection or closes menus. | Ensures no mana is spent if the action is cancelled. | Safety button to prevent accidental card plays. | 100 |
| xbox | `xbox_y` | Y Button | Triggers the Hero Power. | Mana cost is deducted and effect is applied to the board. | Used to weave in hero abilities between card plays. | 120 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Hearthstone. | Verifies rapid input timing (100-150ms window) for responsive execution in Hearthstone. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
