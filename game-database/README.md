# AIGAMERIA Canonical Game Database

Welcome to the **AIGAMERIA GitHub Game Data Hub ('Docs-as-Code')**. Clean, verified Markdown tables and machine-readable JSON packs for every supported title in the AIGAMERIA ecosystem.

| Game ID | Game Name | Realm | Buttons | Tricks | Maps | Q&A | Hub |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `apex` | **Apex Legends** | `shooter` | 20 | 20 | 4 | 6 | [Open](./apex/README.md) |
| `assassins-creed` | **Assassin's Creed** | `story` | 10 | 4 | 1 | 1 | [Open](./assassins-creed/README.md) |
| `cod` | **Call of Duty** | `shooter` | 12 | 14 | 1 | 217 | [Open](./cod/README.md) |
| `cod-mobile` | **Call of Duty: Mobile** | `shooter` | 7 | 4 | 1 | 1 | [Open](./cod-mobile/README.md) |
| `cs2` | **Counter-Strike 2** | `shooter` | 13 | 16 | 4 | 292 | [Open](./cs2/README.md) |
| `cyberpunk` | **Cyberpunk 2077** | `story` | 1 | 19 | 5 | 5 | [Open](./cyberpunk/README.md) |
| `dota2` | **Dota 2** | `strategy` | 10 | 21 | 5 | 184 | [Open](./dota2/README.md) |
| `efootball` | **eFootball** | `sports` | 14 | 5 | 0 | 199 | [Open](./efootball/README.md) |
| `elden-ring` | **Elden Ring** | `story` | 2 | 41 | 5 | 187 | [Open](./elden-ring/README.md) |
| `fc27` | **EA Sports FC 27** | `sports` | 6 | 58 | 3 | 414 | [Open](./fc27/README.md) |
| `fifa` | **FIFA** | `sports` | 7 | 9 | 2 | 3 | [Open](./fifa/README.md) |
| `fortnite` | **Fortnite** | `shooter` | 16 | 22 | 4 | 4 | [Open](./fortnite/README.md) |
| `free-fire` | **Free Fire** | `shooter` | 4 | 4 | 1 | 1 | [Open](./free-fire/README.md) |
| `genshin` | **Genshin Impact** | `story` | 16 | 18 | 4 | 5 | [Open](./genshin/README.md) |
| `god-of-war` | **God of War** | `story` | 16 | 13 | 4 | 3 | [Open](./god-of-war/README.md) |
| `gta-v` | **Grand Theft Auto V** | `story` | 7 | 17 | 5 | 203 | [Open](./gta-v/README.md) |
| `lol` | **League of Legends** | `strategy` | 8 | 21 | 4 | 6 | [Open](./lol/README.md) |
| `minecraft` | **Minecraft** | `story` | 7 | 16 | 3 | 4 | [Open](./minecraft/README.md) |
| `mlbb` | **Mobile Legends: Bang Bang** | `strategy` | 6 | 4 | 1 | 1 | [Open](./mlbb/README.md) |
| `nba2k` | **NBA 2K** | `sports_court` | 2 | 12 | 1 | 220 | [Open](./nba2k/README.md) |
| `overwatch-2` | **Overwatch 2** | `shooter` | 8 | 14 | 3 | 6 | [Open](./overwatch-2/README.md) |
| `pubg` | **PUBG: Battlegrounds** | `shooter` | 12 | 10 | 1 | 4 | [Open](./pubg/README.md) |
| `pubg-mobile` | **PUBG Mobile** | `shooter` | 5 | 3 | 1 | 1 | [Open](./pubg-mobile/README.md) |
| `rainbow-six-siege` | **Rainbow Six Siege** | `shooter` | 9 | 10 | 3 | 2 | [Open](./rainbow-six-siege/README.md) |
| `red-dead` | **Red Dead Redemption 2** | `story` | 1 | 19 | 4 | 5 | [Open](./red-dead/README.md) |
| `resident-evil-4` | **Resident Evil 4** | `story` | 14 | 12 | 5 | 3 | [Open](./resident-evil-4/README.md) |
| `rocket-league` | **Rocket League** | `sports_court` | 12 | 19 | 4 | 7 | [Open](./rocket-league/README.md) |
| `starcraft` | **StarCraft II** | `strategy` | 6 | 14 | 3 | 3 | [Open](./starcraft/README.md) |
| `street-fighter-6` | **Street Fighter 6** | `sports_court` | 16 | 15 | 3 | 4 | [Open](./street-fighter-6/README.md) |
| `tekken-8` | **Tekken 8** | `sports_court` | 14 | 10 | 3 | 2 | [Open](./tekken-8/README.md) |
| `the-last-of-us-2` | **The Last of Us Part II** | `story` | 12 | 12 | 4 | 3 | [Open](./the-last-of-us-2/README.md) |
| `uncharted-4` | **Uncharted 4** | `story` | 10 | 7 | 0 | 1 | [Open](./uncharted-4/README.md) |
| `valorant` | **Valorant** | `shooter` | 10 | 12 | 4 | 219 | [Open](./valorant/README.md) |
| `warzone` | **Call of Duty: Warzone** | `shooter` | 17 | 12 | 1 | 4 | [Open](./warzone/README.md) |
| `wz-mobile` | **Warzone Mobile** | `shooter` | 5 | 3 | 1 | 1 | [Open](./wz-mobile/README.md) |

---
### Ingestion & Sync
To bulk-ingest this entire directory into the live SQLite database (`aigameria_api.sqlite`), run:
```bash
python3 scripts/ingest_github_game_hub.py
```
