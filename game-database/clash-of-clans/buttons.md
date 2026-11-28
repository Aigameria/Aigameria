# Clash of Clans — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Clash of Clans** (`clash-of-clans`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| mobile | `touch_tap` | Single Tap | Selects a building, deploys a single unit, or confirms a menu selection. | Verifies touch registration and unit deployment latency. | Used in rapid succession for 'finger-painting' troop deployment lines. | 50 |
| mobile | `touch_long_press` | Long Press | Opens detailed information panels for troops or buildings in the shop. | Tests the hold-to-info trigger threshold. | Essential for checking troop stats before committing to an upgrade. | 500 |
| mobile | `pinch_zoom` | Pinch | Adjusts the camera zoom level to see the whole base or specific details. | Measures multi-touch scaling responsiveness. | Used during attacks to zoom in for precise spell placement. | 100 |
| mobile | `two_finger_drag` | Two-Finger Drag | Pans the camera across the village or battlefield without deploying troops. | Ensures camera movement doesn't trigger accidental unit drops. | Critical for scouting large bases during the 30-second prep phase. | 80 |
| pc | `pc_left_click` | Left Click | Primary interaction for selecting units and clicking UI buttons. | Validates click-to-action response time on Google Play Games PC. | Used with hotkeys to rapidly switch between troop types. | 30 |
| pc | `pc_scroll_wheel` | Scroll Wheel | Zooms the camera in and out of the village. | Tests incremental zoom steps for smooth navigation. | Allows quick transition from macro strategy to micro unit management. | 50 |
| pc | `pc_key_1` | Key 1 | Selects the first unit or spell in the deployment bar. | Verifies keyboard mapping to the first UI slot. | Part of a 1-2-3 sequence for rapid multi-unit deployment. | 20 |
| pc | `pc_key_q` | Key Q | Activates the Hero ability for the currently selected Hero. | Tests the ability trigger delay during high-particle combat. | Timed with the Grand Warden's Eternal Tome for maximum invincibility. | 40 |
| pc | `pc_space` | Spacebar | Cycles through available troop types in the deployment tray. | Ensures rapid cycling doesn't skip units. | Used to quickly find the Wall Breaker after a main tank is dropped. | 60 |
| xbox | `xbox_a` | Button A | Confirms building placement or upgrades in the village view. | Tests button debounce for menu navigation. | Used in the shop to quickly buy resources or shields. | 100 |
| xbox | `xbox_lb` | Left Bumper | Tabs left through the different shop categories. | Verifies UI pagination speed. | Used to navigate from 'Resources' to 'Defenses' quickly. | 120 |
| ps5 | `ps5_cross` | Cross | Selects a target building for upgrade or movement. | Measures haptic feedback response on selection. | Primary confirm button for all modal popups. | 90 |
| ps5 | `ps5_r2` | R2 Trigger | Accelerates the camera panning speed across the map. | Tests analog pressure sensitivity for pan speed. | Used to quickly scan the edges of the map for hidden Teslas. | 70 |
| pc | `pc_esc` | Escape | Closes the current menu or cancels the current building move. | Ensures immediate UI state reset. | Used to quickly back out of the attack log to the main village. | 30 |
| mobile | `touch_double_tap` | Double Tap | Automatically centers the camera on the Town Hall or Capital Hall. | Tests the double-tap interval detection. | Used to quickly reset perspective after a complex deployment. | 150 |
| pc | `pc_arrow_keys` | Arrow Keys | Moves the camera view in cardinal directions. | Tests directional scrolling smoothness. | Allows for precise camera positioning while using the mouse to deploy. | 40 |
| ps5 | `cross` | Cross (X) | Primary interact, jump or confirm action in Clash of Clans. | Verifies rapid input timing (100-150ms window) for responsive execution in Clash of Clans. | Chains into sprint slides, combo starters, or aerial cancels. | 120 |
| ps5 | `circle` | Circle (O) | Crouch, dodge, slide or cancel action. | Measures defensive reflex and directional evasion reaction time. | Essential for frame-perfect evasion and animation resets. | 130 |
