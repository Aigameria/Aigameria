# Chess — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Chess** (`chess`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `ps5_cross` | Cross (X) | Select a piece or confirm the target square for a move. | Verifies selection latency and ensures the piece highlights within 120ms. | Used in rapid succession during blitz mode to execute pre-moves. | 120 |
| ps5 | `ps5_circle` | Circle | Deselect the currently active piece or cancel a pending move. | Resets the selection state and clears the move-path UI. | Quickly switch between pieces to evaluate different tactical lines. | 100 |
| ps5 | `ps5_square` | Square | Toggle the move history log and notation panel. | Opens the sidebar overlay to review previous algebraic notation. | Hold to scroll through the game history using the D-pad. | 150 |
| ps5 | `ps5_triangle` | Triangle | Toggle the engine analysis or best-move hint overlay. | Triggers the Stockfish evaluation bar and arrow indicators. | Used in training mode to compare player moves with optimal lines. | 200 |
| ps5 | `ps5_l1` | L1 | Step back one move in the game history. | Reverts the board state to the previous ply for review. | Rapidly tap to return to the opening phase. | 80 |
| ps5 | `ps5_r1` | R1 | Step forward one move in the game history. | Advances the board state to the next recorded ply. | Used to fast-forward through a recorded PGN file. | 80 |
| xbox | `xbox_a` | A Button | Pick up a piece or drop it on a valid destination square. | Confirms the move and triggers the clock switch for the opponent. | Primary interaction for executing tactical combinations. | 120 |
| xbox | `xbox_b` | B Button | Cancel the current piece selection or close the menu. | Clears the active square highlight and returns to neutral state. | Used to back out of promotion sub-menus. | 100 |
| xbox | `xbox_x` | X Button | Request a draw or offer a rematch in online play. | Sends a notification to the opponent's UI for confirmation. | Contextual based on game state (Draw/Rematch). | 250 |
| xbox | `xbox_y` | Y Button | Resign the current game. | Requires a long press to prevent accidental forfeits. | Ends the match and updates the Elo rating. | 1000 |
| pc | `pc_left_click` | Left Click | Select piece, drag piece, or click destination square. | Standard mouse interaction for drag-and-drop mechanics. | Essential for bullet chess speed and precision. | 50 |
| pc | `pc_right_click` | Right Click | Draw arrows or highlight squares for planning. | Visual aid tool that does not affect the actual game state. | Hold and drag to create multi-square tactical arrows. | 50 |
| pc | `pc_space` | Spacebar | Jump to the most recent move in the game history. | Instantly snaps the board view to the current live position. | Used after reviewing lines to return to the active clock. | 100 |
| pc | `pc_esc` | Escape | Open the settings menu or exit full-screen mode. | Interrupts UI overlays and returns to the main dashboard. | Used to quickly exit analysis mode. | 150 |
| pc | `pc_scroll_wheel` | Scroll Wheel | Iterate through the move history list. | Provides granular control over move-by-move analysis. | Scroll up for previous moves, down for next moves. | 30 |
| pc | `pc_f5` | F5 | Flip the board perspective (White/Black view). | Rotates the 8x8 grid 180 degrees for the player. | Used to analyze the position from the opponent's perspective. | 200 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Chess. | Verifies rapid input timing (100-150ms window) for responsive execution in Chess. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
