# League of Legends — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **League of Legends** (`lol`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `4` | Trinket Ward / Vision | Places stealth ward to reveal fog of war | Trainer monitors deep river ward placement timing before objective spawn | Place ward in enemy jungle cross-path 60s before Dragon | 100 |
| pc | `a` | Attack Move Click | Attacks nearest target to cursor while maintaining optimal range | Trainer evaluates kite rhythm (Orb Walking) at max auto-attack range | Attack move -> click away -> attack move | 80 |
| pc | `d` | Summoner Spell 1 (Flash) | Instant 400-unit blink in cursor direction | Trainer measures reaction flash evasion against lethal skillshots | Flash over wall to break vision | 40 |
| pc | `e` | Mobility / Engage Skill E | Dashes, repositions, or pulls target | Trainer measures animation-cancel chaining into Flash | Cast E -> Flash mid-animation to extend range | 90 |
| pc | `f` | Summoner Spell 2 (Ignite/Teleport) | Applies true damage and grievous wounds, or teleports to lane | Trainer monitors ignite kill threshold calculations | Apply ignite early in trade to cut healing by 50% | 70 |
| pc | `q` | Primary Skill Q | Casts champion primary damage or skillshot ability | Trainer measures skillshot aim deviation and minion collision bypass | Thread skillshot through minion wave | 110 |
| pc | `r` | Ultimate Skill R | Unleashes champion signature ultimate | Trainer checks level 6 / 11 / 16 power spike execution | Confirm ally CC -> unleash R finisher | 190 |
| pc | `w` | Utility / Defensive Skill W | Casts shield, crowd control, or zone control ability | Trainer evaluates defensive cooldown interception against enemy dives | Cast W to absorb incoming burst combo | 120 |
