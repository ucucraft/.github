# UCUCraft navigation

One page to find your way around the UCUCraft repos: where to start, which repo owns which behaviour, and every document they hold. For the cross-repo contracts, build dependencies and plugin versions in detail, see the [repository map](https://github.com/ucucraft/ucucraft-map/blob/main/WORKSPACE_MAP.md).

## Start here

| If you want to | Read |
|---|---|
| See what is in the game | The [wiki](https://ucucraft.github.io): every creature, ship and item as a 3D model, and how the server works |
| Write or change a plugin | [Plugin conventions](https://github.com/ucucraft/ucucraft-map/blob/main/CONVENTIONS.md): names, versions, permissions, messages, the shared action bar |
| Understand how the repos fit together | [Repository map](https://github.com/ucucraft/ucucraft-map/blob/main/WORKSPACE_MAP.md): owners, contracts between plugins, build context, versions |
| Balance the game | [Progression guide](https://github.com/ucucraft/ucucraft-map/blob/main/PROGRESSION.md): era costs, gear-based mob scaling, regional drops, trims |
| Work with an AI agent | Every repo has a `CLAUDE.md` with its own rules and pitfalls; read it before changing that repo |

## Where each change lives

| To change | Repo | First read |
|---|---|---|
| Terrain, biomes, regions, ore provinces, trees | [ucucraft-map](https://github.com/ucucraft/ucucraft-map) | [project handoff](https://github.com/ucucraft/ucucraft-map/blob/main/PROJECT_HANDOFF.md) · [generator mod](https://github.com/ucucraft/ucucraft-map/blob/main/mod/README.md) |
| Seasons, temperature, rain, fog, wind, weather events | [ucucraft-weather](https://github.com/ucucraft/ucucraft-weather) | [README](https://github.com/ucucraft/ucucraft-weather/blob/main/README.md) · [test protocol](https://github.com/ucucraft/ucucraft-weather/blob/main/docs/TEST_PROTOCOL.md) |
| Which plants grow where, the climate map | [ucucraft-natural-resources](https://github.com/ucucraft/ucucraft-natural-resources) | [README](https://github.com/ucucraft/ucucraft-natural-resources/blob/main/README.md) · [plant table](https://github.com/ucucraft/ucucraft-natural-resources/blob/main/src/main/resources/config.yml) |
| Scheduled events, Enderstone Blight | [ucucraft-weather](https://github.com/ucucraft/ucucraft-weather) (was ucucraft-worldevents, archived) | [README](https://github.com/ucucraft/ucucraft-weather/blob/main/README.md#world-events-and-the-enderstone-blight) |
| Countries, claims, diplomacy, eras, paths, vaults, raids | [ucucraft-countries](https://github.com/ucucraft/ucucraft-countries) | [docs](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/README.md) · [config reference](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/CONFIG.md) |
| Professions, class scrolls, smithing, runes, minigames | [ucucraft-skills](https://github.com/ucucraft/ucucraft-skills) | [architecture](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/architecture.md) · [class guides](https://github.com/ucucraft/ucucraft-skills/tree/main/docs) |
| Crops, seeds, dishes and how they grow | [ucucraft-farming](https://github.com/ucucraft/ucucraft-farming) | [README](https://github.com/ucucraft/ucucraft-farming/blob/main/README.md) · [test protocol](https://github.com/ucucraft/ucucraft-farming/blob/main/TEST_PROTOCOL.md) |
| Item IDs, recipes, armour, textures, the resource pack | [ucucraft-items](https://github.com/ucucraft/ucucraft-items) | [README](https://github.com/ucucraft/ucucraft-items/blob/main/README.md) · [item definitions](https://github.com/ucucraft/ucucraft-items/blob/main/src/main/resources/config.yml) |
| Mob looks, spawns, difficulty, drops, mounts, pirates, the 3D models | [ucucraft-mobs](https://github.com/ucucraft/ucucraft-mobs) | [README](https://github.com/ucucraft/ucucraft-mobs/blob/main/README.md) · [mob design](https://github.com/ucucraft/ucucraft-mobs/blob/main/MOB_DESIGN.md) · [spawns and drops](https://github.com/ucucraft/ucucraft-mobs/blob/main/REGIONAL_VARIANTS.md) |
| Loot chests | [ucucraft-lootchests](https://github.com/ucucraft/ucucraft-lootchests) | [README](https://github.com/ucucraft/ucucraft-lootchests/blob/main/README.md) · [loot tables](https://github.com/ucucraft/ucucraft-lootchests/blob/main/src/main/resources/tables.yml) |
| Ships players build and sail | [BlockShips](https://github.com/ucucraft/BlockShips) | [README](https://github.com/ucucraft/BlockShips/blob/main/README.md) · [flight model](https://github.com/ucucraft/BlockShips/blob/main/docs/flight-model.md) |
| PvP rules, combat tagging, item limits, voice chat | [ucucraft-utils](https://github.com/ucucraft/ucucraft-utils) | [README](https://github.com/ucucraft/ucucraft-utils/blob/main/README.md) |
| Registration, logins, Telegram linking, login modes | [ucucraft-auth](https://github.com/ucucraft/ucucraft-auth) | [README](https://github.com/ucucraft/ucucraft-auth/blob/main/README.md) · [test protocol](https://github.com/ucucraft/ucucraft-auth/blob/main/TEST_PROTOCOL.md) |
| Support tickets, ticket types, the Telegram help desk | [ucucraft-tickets](https://github.com/ucucraft/ucucraft-tickets) | [README](https://github.com/ucucraft/ucucraft-tickets/blob/main/README.md) · [types and routing](https://github.com/ucucraft/ucucraft-tickets/blob/main/src/main/resources/config.yml) |
| The wiki: design, menu, hand-written pages | [ucucraft.github.io](https://github.com/ucucraft/ucucraft.github.io) | [README](https://github.com/ucucraft/ucucraft.github.io/blob/main/README.md) · [mechanics pages](https://github.com/ucucraft/ucucraft.github.io/tree/main/docs/mechanics) |
| The wiki: generated model pages and the 3D viewer | [ucucraft-mobs](https://github.com/ucucraft/ucucraft-mobs) | [art/wiki.py](https://github.com/ucucraft/ucucraft-mobs/blob/main/art/wiki.py) · [art/wiki/](https://github.com/ucucraft/ucucraft-mobs/tree/main/art/wiki) |
| This page and the organization profile | [.github](https://github.com/ucucraft/.github) | [NAVIGATION.md](https://github.com/ucucraft/.github/blob/main/NAVIGATION.md) · [profile](https://github.com/ucucraft/.github/blob/main/profile/README.md) |

## Every document

Each repo also has a `README.md` (what it does, Commands, Permissions, Placeholders, Messages) and a `CLAUDE.md` (agent guide).

**[ucucraft-map](https://github.com/ucucraft/ucucraft-map)** · The world, and the documents that span every repo

- [README.md](https://github.com/ucucraft/ucucraft-map/blob/main/README.md): Map overview and the older terrain exporter
- [CONVENTIONS.md](https://github.com/ucucraft/ucucraft-map/blob/main/CONVENTIONS.md): Plugin conventions shared by every repo
- [WORKSPACE_MAP.md](https://github.com/ucucraft/ucucraft-map/blob/main/WORKSPACE_MAP.md): Repository map: owners, contracts, build context, versions
- [PROGRESSION.md](https://github.com/ucucraft/ucucraft-map/blob/main/PROGRESSION.md): Progression and balance guide
- [TRADE_ERAS.md](https://github.com/ucucraft/ucucraft-map/blob/main/TRADE_ERAS.md): Proposed post-Iron trade eras
- [PROJECT_HANDOFF.md](https://github.com/ucucraft/ucucraft-map/blob/main/PROJECT_HANDOFF.md): Map builds, saves and deployment history
- [LIVING_RESOURCES_HANDOFF.md](https://github.com/ucucraft/ucucraft-map/blob/main/LIVING_RESOURCES_HANDOFF.md): Design of regional plant growth
- [WEATHER_HANDOFF.md](https://github.com/ucucraft/ucucraft-map/blob/main/WEATHER_HANDOFF.md): Regional weather handoff
- [MOBS_HANDOFF.md](https://github.com/ucucraft/ucucraft-map/blob/main/MOBS_HANDOFF.md): Mob redesign handoff and rollout
- [mod/README.md](https://github.com/ucucraft/ucucraft-map/blob/main/mod/README.md): The generator mod
- [mod/TERRAIN_DESIGN.md](https://github.com/ucucraft/ucucraft-map/blob/main/mod/TERRAIN_DESIGN.md): Terrain techniques for the layout

**[ucucraft-countries](https://github.com/ucucraft/ucucraft-countries)**

- [docs/README.md](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/README.md): Commands, permissions, placeholders and messages
- [docs/CONFIG.md](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/CONFIG.md): config.yml reference
- [docs/PATHS.md](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/PATHS.md): Paths reference
- [docs/UI.md](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/UI.md): The Charter Hall menus
- [docs/RAIDS_PLAN.md](https://github.com/ucucraft/ucucraft-countries/blob/main/docs/RAIDS_PLAN.md): Raids, breach charges and social rating
- [notes/DYNMAP.md](https://github.com/ucucraft/ucucraft-countries/blob/main/notes/DYNMAP.md): Building Dynmap for Paper 26.x

**[ucucraft-skills](https://github.com/ucucraft/ucucraft-skills)**

- [docs/architecture.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/architecture.md): Architecture
- [docs/adding-a-class.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/adding-a-class.md): Adding a class
- [docs/adding-a-minigame.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/adding-a-minigame.md): Adding a minigame
- [docs/minigames.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/minigames.md): Minigames
- [docs/modifiers.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/modifiers.md): Modifiers
- [docs/blacksmith.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/blacksmith.md): Blacksmith
- [docs/hunter.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/hunter.md): Hunter
- [docs/runesmith.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/runesmith.md): Runesmith
- [docs/thief.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/thief.md): Thief
- [docs/warrior.md](https://github.com/ucucraft/ucucraft-skills/blob/main/docs/warrior.md): Warrior

**[ucucraft-mobs](https://github.com/ucucraft/ucucraft-mobs)**

- [BESTIARY.md](https://github.com/ucucraft/ucucraft-mobs/blob/main/BESTIARY.md): Every mob
- [REGIONAL_VARIANTS.md](https://github.com/ucucraft/ucucraft-mobs/blob/main/REGIONAL_VARIANTS.md): Spawn rules and drops
- [MOB_DESIGN.md](https://github.com/ucucraft/ucucraft-mobs/blob/main/MOB_DESIGN.md): How to design a mob

**[ucucraft-weather](https://github.com/ucucraft/ucucraft-weather)**

- [docs/TEST_PROTOCOL.md](https://github.com/ucucraft/ucucraft-weather/blob/main/docs/TEST_PROTOCOL.md): In-game test protocol

**[ucucraft-farming](https://github.com/ucucraft/ucucraft-farming)**

- [TEST_PROTOCOL.md](https://github.com/ucucraft/ucucraft-farming/blob/main/TEST_PROTOCOL.md): In-game test protocol

**[ucucraft-auth](https://github.com/ucucraft/ucucraft-auth)**

- [TEST_PROTOCOL.md](https://github.com/ucucraft/ucucraft-auth/blob/main/TEST_PROTOCOL.md): In-game test protocol

**[BlockShips](https://github.com/ucucraft/BlockShips)**

- [docs/flight-model.md](https://github.com/ucucraft/BlockShips/blob/main/docs/flight-model.md): Flight and propulsion model
- [docs/issues.md](https://github.com/ucucraft/BlockShips/blob/main/docs/issues.md): Known issues
- [TODO.md](https://github.com/ucucraft/BlockShips/blob/main/TODO.md): To do

**[ucucraft.github.io](https://github.com/ucucraft/ucucraft.github.io)**

- [docs/mechanics/index.md](https://github.com/ucucraft/ucucraft.github.io/blob/main/docs/mechanics/index.md): Mechanics pages (placeholders)
- [docs/about.md](https://github.com/ucucraft/ucucraft.github.io/blob/main/docs/about.md): How the wiki is built

Items, Natural Resources, Loot Chests, Utils and Tickets keep everything in their README.

## How the plugins depend on each other

Arrows run from the plugin that uses something to the one that provides it. The [contracts table](https://github.com/ucucraft/ucucraft-map/blob/main/WORKSPACE_MAP.md#cross-repo-contracts) says exactly what must agree.

```text
Mobs ─────────────► Countries, Items, Weather, Natural Resources, Skills
Farming ──────────► Items (required), Weather, Natural Resources
Weather ──────────► Natural Resources, Countries, Items, Dynmap
Skills ───────────► Countries, Items
Items ────────────► Skills (blacksmith hammer)
BlockShips ───────► Countries (ship eras)
Natural Resources ► Map (baked climate raster)
Wiki ─────────────► Mobs (models), Items, Weather, Farming (facts)
Tickets ──────────► Auth (optional: who a Telegram user is)
```

Auth and Tickets each need a Telegram bot of their own: Telegram lets only one program read a bot's updates.

Every plugin shares the action bar with Weather's season line through the `ucucraft-actionbar` player metadata (see [the conventions](https://github.com/ucucraft/ucucraft-map/blob/main/CONVENTIONS.md#sharing-the-action-bar)).

## Issues

Every repo uses the same three issue forms from this repo: **Bug**, **Feature** and **Testing** (something to test in game, or the results of a test run). Each one sets its label and issue type.

Known bugs and what is still to test are listed in each repo's `TESTING.md`, one issue per entry. `scripts/sync_issues.py` in this repo opens the issues.

## Keeping this page current

Update this page in the same change that adds, renames or retires a repo or moves a document. Contract and version changes go in the repository map instead.
