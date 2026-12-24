# Escalation shorts

Five shorts in the "if you… but… so you…" format of [this SmartCode video](https://www.tiktok.com/@smartcode_academy_ua/video/7722434978516192533). One relatable problem, a chain of tricks that each solve the last problem and cause the next, and a twist at the end. Every beat is a real server mechanic, shown as it is said.

How they differ from [SHORTS_V2](SHORTS_V2.md):

- Second person, present tense, one running story instead of a list of facts.
- Captions show one to three words at a time, low in the frame, with the key word in yellow. No labels beside things.
- A new picture on every beat (one to three seconds), and the camera keeps moving.
- The narrator is a little faster: the take is sped up about 1.15 times.
- The end is a twist, then the usual invite («Можна пограти на УКУ-крафті», or the 27 December line before the launch).

Facts come from the wiki and the earlier shorts that were checked against the code. Each script lists the ones it leans on.

## S1 Розлом

> Якщо ти хочеш у Незер, портал тут не запалиш. Рамка просто стоїть. Тому ти чекаєш на розлом. Він відкривається десь раз на три години, лише на двадцять хвилин, і далеко від усіх країн. Тож ти сідлаєш коня й женеш по дорозі, бо на дорозі кінь швидший. Ти встигаєш і стрибаєш у портал. А там фортеця! Але над головою смуга: до закриття п'ять хвилин. Ти копаєш до останнього і на тридцяти секундах біжиш назад. Хто не вийде вчасно, помре в Незері, а речі лишаться там. Ти вилітаєш за секунду до кінця. А друг, що вийшов із гри просто в Незері, коли зайде, одразу помре. Можна пограти на УКУ-крафті.

| Beat | Picture |
|---|---|
| портал не запалиш | Flint and steel on an obsidian frame, nothing happens |
| чекаєш на розлом | A column of purple sparks far off over wild land |
| раз на три години | The rift portal standing on open ground, no country in sight |
| по дорозі | Riding a horse fast along a dirt path, low tracking shot |
| стрибаєш у портал | Into the rift |
| фортеця, смуга | Nether fortress, the rift boss bar at the top |
| копаєш до останнього | Mining, then running back |
| хто не вийде вчасно | An actor left behind as the portal closes |
| за секунду до кінця | Out of the portal on the overworld side as it goes |
| друг, що вийшов із гри | The friend standing in the Nether, then gone |

Facts: rifts every three hours or so for 20 minutes, 400 to 3,000 blocks from spawn, away from country land; a boss bar counts down; warnings at 5 minutes, 1 minute, 30 and 10 seconds; whoever is left dies and their things stay; logging out in the Nether means dying at the next login while no rift is open (wiki, World events). Horses are 35% faster on roads (Utils `road-speed`, not live yet).

## S2 Кракен

> Якщо ти везеш скарб кораблем, а кракен хапає корпус, корабель стає. Тому ти відходиш від борту на середину палуби. Але кракен піднімає щупальця й цілить просто в тебе. Тож ти відскакуєш, і він б'є в порожні дошки. Але друг саме дивився на воду. Кракен хапає його й тягне за борт, під воду. Тоді ти стрибаєш слідом і рубаєш кракена мечем, ще й ще. Він відпускає друга й тікає в хмарі чорнила. Ви вилазите на палубу й радієте. А за кілька секунд він вертається. Корабель кракен не потопить. Але й не відпустить. Можна пограти на УКУ-крафті.

Facts: the kraken grips the hull and holds the ship; it winds up, slams a marked spot and drags whoever it catches overboard and under; enough wounds make it let go and flee in ink; sea creatures never sink a hull (wiki, Mobs; tested on a scratch server 2026-12-23, it came back about 13 seconds later).

## S3 Рейд

> Якщо на твою країну йдуть рейдери, знай: ламати її можна, тільки поки хтось із вас поруч. Тому ти тікаєш за сім чанків. Але земля відкрита ще п'ять хвилин, і рейдери ламають стіну. Тож наступного разу ви не тікаєте. Уся країна стоїть удома й не рухається. Бо хто довго не рухається, того сервер не рахує. Рейдери б'ють стіну, а вона не ламається. Але в них є пробивний заряд. Він бере навіть зачинену землю. Вибух! Скриня біля стіни ціла, але десята частина речей висипається. Рейдери хапають їх і тікають. За пів години стіна сама стане на місце, а країна зачиниться на дві години. Але речі ніхто не поверне. А ви стоїте далі. Можна пограти на УКУ-крафті.

Rewritten on 2026-12-23 for the new raid rules (Countries `70bfdcb`).

Facts: land is open only while a citizen who is not away is on it or within 7 chunks, and for 5 minutes after; a citizen who does nothing for 5 minutes counts as away; a breach charge works on closed land too (not in grace or under a shield), never breaks containers, but every container within 3 blocks spills 10% of its items once per raid; damage is put back after 30 minutes and the country gets a 2-hour shield, but spilled items are not returned (Countries `docs/CONFIG.md`, sections Raids and Breach charge).

## S4 Пірати

> Якщо за твоїм кораблем женуться Чорні вітрила, спершу вони стріляють, а потім кидають гаки й лізуть на палубу. Тому ти не чекаєш і сам перестрибуєш до них. Але там уся команда. Тож ти не б'єшся з усіма, а біжиш до ватажка на шканцях. Ватажок падає, і вся команда зникає. Але корабель починає тонути: у тебе дві хвилини. Ти клікаєш штурвал, присідаєш і клікаєш ще раз. Корабель твій, разом зі скарбом. Але він стоїть на якорі. Бо плисти на ньому можна лише з Незеритової доби. А ваша країна ще в Залізній. Можна пограти на УКУ-крафті.

Facts: pirates shoot, then hook and board; beating the leader on the quarterdeck removes the crew and unlocks the coffer; the beaten ship sinks after two minutes; claim it with a click, sneak and a second click; the loot goes aboard; without custom ships the ship stays moored until the country unlocks them in the Netherite Age (wiki, Pirates; shorts V18, G5).

## S5 Теплиця

> Якщо взимку пшениця надворі не росте, ти будуєш теплицю. Але вона не працює, бо в стіні одна дірка. Тому ти латаєш стіни, кладеш плаский скляний дах і зачиняєш двері. Усередині тягне до двадцяти двох градусів, і пшениця росте. Але сам ти мерзнеш, щойно виходиш. Тож ти вдягаєш шубу: на морозі вона дає плюс вісім. Але до тебе в теплицю погрітися приходить уся країна. А хтось лишає двері відчиненими. І теплиця знову не працює. Можна пограти на УКУ-крафті.

Facts: wheat doesn't grow outdoors in winter; a greenhouse needs solid walls, at most 11 by 11 inside, a flat glass roof 2 to 6 blocks above the plants and a closed door, and then pulls toward 22 °C; a fur coat gives +8 °C in the cold (shorts V14, V15, V09).

The loop ending (the door open again) is meant to send the viewer back to the start.
