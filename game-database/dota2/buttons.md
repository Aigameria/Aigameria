# Dota 2 — Button & Trial Action Matrix

Granular controller and keyboard/mouse mappings for **Dota 2** (`dota2`), including real-time AIGAMERIA Controller Trainer trial behaviors, input timings, and combo chaining.

| Platform | Button ID | Label | Normal Action | Trial / Trainer Behavior | Combo Context | Timing (ms) |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| pc | `1` | Item Slot 1 / Blink Dagger | Activates primary utility item or instant Blink Dagger | Trainer verifies blink escape reaction time (<120ms) upon taking damage | Blink out within 3s damage disable window | 40 |
| pc | `2` | Item Slot 2 / BKB | Activates Black King Bar spell immunity | Trainer checks pre-emptive BKB pop before enemy disables land | Pop BKB -> initiate team fight | 60 |
| pc | `a` | Attack Move / Deny | Attack moves to point or denies allied creep below 50% HP | Trainer measures last-hit and deny damage thresholds (±15 HP) | Time attack animation to hit exactly as allied creep enters deny range | 85 |
| pc | `e` | Ability 3 / Passive/Active | Casts third skill or activates passive steroid | Trainer checks uptime efficiency during engagements | Activate before committing to trade | 100 |
| pc | `q` | Ability 1 / Spell Q | Casts hero first ability | Trainer evaluates cast range boundary and target acquisition speed | Cast Q -> target hero -> queue next command | 120 |
| pc | `r` | Ultimate Ability | Unleashes ultimate team-fight spell | Trainer monitors cooldown alignment and BKB (Black King Bar) piercing | Wait out enemy spell immunity -> cast R | 220 |
| pc | `s` | Stop / Cancel Animation | Instantly halts current action or cancels spell wind-up | Trainer evaluates fake-cast animation baiting (cancel spell before cast point) | Begin cast -> tap S to bait enemy BKB or blink | 70 |
| pc | `space` | Select Hero / Center | Centers camera view directly over hero | Trainer evaluates map-awareness camera panning vs snap-back hero center | Pan across map -> tap space twice to recenter | 50 |
| pc | `tab` | Cycle Controlled Units | Cycles selection through summoned units, illusions, or creeps | Trainer measures micro-management rotation across micro units | Tab -> cast creep stun -> tab -> main hero | 90 |
| pc | `w` | Ability 2 / Spell W | Casts hero second ability | Trainer tracks crowd control chaining duration with teammates | Chain stun immediately as previous CC ends | 130 |
