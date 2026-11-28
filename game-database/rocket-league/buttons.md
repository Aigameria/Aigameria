# Rocket League — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Rocket League** (`rocket-league`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| ps5 | `circle` | Boost | Expends boost meter for explosive acceleration and aerial flight | Trainer monitors supersonic speed transition (2200 uu/s) and feathering efficiency | Feather boost in short taps to maintain supersonic speed | 60 |
| ps5 | `cross` | Jump / Dodge / Flip | Jumps off surface; double tap with direction stick for directional dodge | Trainer measures speedflip 45-degree cancel latency (within 50ms) | Diagonal flip -> pull stick opposite to cancel flip | 45 |
| ps5 | `l1` | Directional Air Roll Left | Dedicated left rotation roll around car longitudinal axis | Trainer measures tornado spin adjustments for aerial double touches | Jump -> boost -> hold L1 for aerial vector control | 80 |
| ps5 | `r1` | Directional Air Roll Right | Dedicated right rotation roll around car longitudinal axis | Trainer tests directional air roll recovery and ceiling shots | Ceiling drop -> Air Roll Right -> flip reset | 80 |
| ps5 | `square` | Powerslide / Air Roll | Enables sharp handbrake ground turns and free air orientation | Trainer evaluates landing recovery on all 4 wheels for momentum conservation | Hold powerslide when landing sideways | 70 |
| ps5 | `triangle` | Ball Cam Toggle | Toggles camera lock between ball trajectory and car front | Trainer tracks ball cam flick timing during boost pad pickups | Flick off ball cam for 0.5s to align boost pad -> flick back | 40 |
| xbox | `a` | Jump / Dodge / Flip | Jumps off surface; double tap with direction stick for directional dodge | Trainer measures speedflip 45-degree cancel latency (within 50ms) | Diagonal flip -> pull stick opposite to cancel flip | 45 |
| xbox | `b` | Boost | Expends boost meter for explosive acceleration and aerial flight | Trainer monitors supersonic speed transition (2200 uu/s) and feathering efficiency | Feather boost in short taps to maintain supersonic speed | 60 |
| xbox | `lb` | Directional Air Roll Left | Dedicated left rotation roll around car longitudinal axis | Trainer measures tornado spin adjustments for aerial double touches | Jump -> boost -> hold L1 for aerial vector control | 80 |
| xbox | `rb` | Directional Air Roll Right | Dedicated right rotation roll around car longitudinal axis | Trainer tests directional air roll recovery and ceiling shots | Ceiling drop -> Air Roll Right -> flip reset | 80 |
| xbox | `x` | Powerslide / Air Roll | Enables sharp handbrake ground turns and free air orientation | Trainer evaluates landing recovery on all 4 wheels for momentum conservation | Hold powerslide when landing sideways | 70 |
| xbox | `y` | Ball Cam Toggle | Toggles camera lock between ball trajectory and car front | Trainer tracks ball cam flick timing during boost pad pickups | Flick off ball cam for 0.5s to align boost pad -> flick back | 40 |
