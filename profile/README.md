# UCUCraft

A Minecraft server on **the Sundered Sea**, a hand-built archipelago where every region has its own climate, seasons and weather, its own crops and creatures, and pirates on the water between. Players found countries, take up professions, farm the land and sail ships.

**[Wiki](https://ucucraft.github.io)** · **[Navigation](https://github.com/ucucraft/.github/blob/main/NAVIGATION.md)** · **[Plugin conventions](https://github.com/ucucraft/ucucraft-map/blob/main/CONVENTIONS.md)** · **[Repository map](https://github.com/ucucraft/ucucraft-map/blob/main/WORKSPACE_MAP.md)**

## Repositories

**The world**

| Repo | What it does |
|---|---|
| [ucucraft-map](https://github.com/ucucraft/ucucraft-map) | The Sundered Sea itself: Fabric terrain generation, regions, climate belts and ore provinces. Also home to the conventions, the repository map and the design handoffs |
| [ucucraft-weather](https://github.com/ucucraft/ucucraft-weather) | Regional seasons, temperature, rain, fog and wind, weather systems that drift with the wind, and events such as eclipses, eruptions and tsunamis |
| [ucucraft-natural-resources](https://github.com/ucucraft/ucucraft-natural-resources) | Plants grow by region and climate belt, and the climate map other plugins read |
| [ucucraft-worldevents](https://github.com/ucucraft/ucucraft-worldevents) | Scheduled world events and Enderstone Blight ore deposits |

**Playing on it**

| Repo | What it does |
|---|---|
| [ucucraft-countries](https://github.com/ucucraft/ucucraft-countries) | Countries, claims, diplomacy, shared vaults, and eras that unlock equipment and ships |
| [ucucraft-skills](https://github.com/ucucraft/ucucraft-skills) | Optional professions: class scrolls, smithing, rune carving and trim enchanting |
| [ucucraft-farming](https://github.com/ucucraft/ucucraft-farming) | Regional crops that grow with the weather, and the dishes cooked from them |
| [ucucraft-items](https://github.com/ucucraft/ucucraft-items) | Custom ores, rose-gold equipment, profession tools, season and weather items, and the resource pack |
| [ucucraft-mobs](https://github.com/ucucraft/ucucraft-mobs) | 373 animated creatures over the vanilla mobs, regional spawns, mounts, swarms and the pirate fleet |
| [ucucraft-lootchests](https://github.com/ucucraft/ucucraft-lootchests) | Loot chests that refill on their own timers |
| [BlockShips](https://github.com/ucucraft/BlockShips) | Ships built from blocks and sailed, gated by country era (UCUCraft fork) |

**Running the server**

| Repo | What it does |
|---|---|
| [ucucraft-utils](https://github.com/ucucraft/ucucraft-utils) | Server rules: PvP, combat tagging, item limits and voice chat |
| [ucucraft-auth](https://github.com/ucucraft/ucucraft-auth) | Registration and logins: a Telegram link for everyone, then password, Telegram approval or trusted IPs |
| [ucucraft-tickets](https://github.com/ucucraft/ucucraft-tickets) | Support tickets by type (bugs, country progression, rules, reports, appeals), opened in game or through the Telegram help desk bot |
| [ucucraft.github.io](https://github.com/ucucraft/ucucraft.github.io) | The wiki at ucucraft.github.io, rebuilt from the other repos |

## Working on it

The plugins target Paper 26.4 build 61 and Java 25. Several build against their neighbours, so clone every repo side by side in one folder:

```sh
mkdir ucucraft && cd ucucraft
gh repo list ucucraft --limit 100 --json name --jq '.[].name' | xargs -I{} gh repo clone ucucraft/{}
```

Then start from [NAVIGATION.md](https://github.com/ucucraft/.github/blob/main/NAVIGATION.md), which says where each kind of change lives and lists every document across the repos.
