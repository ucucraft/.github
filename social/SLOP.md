# Escalation shorts

Fifteen shorts in the "if you… but… so you…" format of [this SmartCode video](https://www.tiktok.com/@smartcode_academy_ua/video/7722434978516192533). One relatable problem, a chain of tricks that each solve the last problem and cause the next, and a twist at the end. Every beat is a real server mechanic, shown as it is said.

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

> Якщо на твою країну йдуть рейдери, найхитріше просто завмерти. Бо хто п'ять хвилин не рухається, того сервер не рахує. Тому вся країна стоїть удома, як статуї. Рейдери б'ють стіну, а вона не ламається. Тоді вони дістають пробивний заряд. А він шипить і гасне, бо вдома ніби нікого. Рейдери вже йдуть геть. Але один із вас захотів їсти. Він дістає хліб, і земля одразу відкрита! Рейдери вертаються із зарядом. Вибух! Скрині біля стіни цілі, але десята частина речей висипається. Рейдери хапають їх і тікають. Тож наступного разу ви спершу їсте. А потім стоїте далі. Можна пограти на УКУ-крафті.

Rewritten on 2026-12-24 for the rule that breach charges fizzle on closed land (`breach.closed-land: false`, on top of Countries `06f8d14`). Post it only once that build is on the live server: before it, a charge breaks into closed land and the trick fails.

Facts: land is open only while a citizen who isn't AFK is on it or within 7 chunks, and for 5 minutes after; a citizen who does nothing for 5 minutes is AFK, and any click, eating included, ends that at once; on closed land blocks don't break and a breach charge fizzles and stays in the hand; on open land it breaks blocks but never containers, and every container within 3 blocks spills 10% of its items once per raid (Countries `docs/CONFIG.md`, sections Raids and Breach charge).

## S4 Пірати

> Якщо за твоїм кораблем женуться Чорні вітрила, спершу вони стріляють, а потім кидають гаки й лізуть на палубу. Тому ти не чекаєш і сам перестрибуєш до них. Але там уся команда. Тож ти не б'єшся з усіма, а біжиш до ватажка на шканцях. Ватажок падає, і вся команда зникає. Але корабель починає тонути: у тебе дві хвилини. Ти клікаєш штурвал, присідаєш і клікаєш ще раз. Корабель твій, разом зі скарбом. Але він стоїть на якорі. Бо плисти на ньому можна лише з Незеритової доби. А ваша країна ще в Залізній. Можна пограти на УКУ-крафті.

Facts: pirates shoot, then hook and board; beating the leader on the quarterdeck removes the crew and unlocks the coffer; the beaten ship sinks after two minutes; claim it with a click, sneak and a second click; the loot goes aboard; without custom ships the ship stays moored until the country unlocks them in the Netherite Age (wiki, Pirates; shorts V18, G5).

## S5 Теплиця

> Якщо взимку пшениця надворі не росте, ти будуєш теплицю. Але вона не працює, бо в стіні одна дірка. Тому ти латаєш стіни, кладеш плаский скляний дах і зачиняєш двері. Усередині тягне до двадцяти двох градусів, і пшениця росте. Але сам ти мерзнеш, щойно виходиш. Тож ти вдягаєш шубу: на морозі вона дає плюс вісім. Але до тебе в теплицю погрітися приходить уся країна. А хтось лишає двері відчиненими. І теплиця знову не працює. Можна пограти на УКУ-крафті.

Facts: wheat doesn't grow outdoors in winter; a greenhouse needs solid walls, at most 11 by 11 inside, a flat glass roof 2 to 6 blocks above the plants and a closed door, and then pulls toward 22 °C; a fur coat gives +8 °C in the cold (shorts V14, V15, V09).

The loop ending (the door open again) is meant to send the viewer back to the start.

## S6–S15

Cut from the clean footage of the older shorts, with new scripts and new voice. Nothing was filmed for them; the clips are listed in `slop.py` (`CLIPS`). Leave a few days between one of these and the short its shots come from.

## S6 Хата

> Якщо ти ставиш хату біля моря, у вікно заходить цунамі. Тому ти тікаєш жити далеко в поле. Але там торнадо, і воно забирає тебе в небо. Тож ти ставиш нову хату біля гори. Але ця гора виявляється вулканом. Шматок магми летить у дах, і хати вже немає. Тоді ти будуєш хату просто на воді, ставиш штурвал, і вона стає кораблем. Тепер хата сама тікає від будь-якої біди. Але в морі її вже чекає кракен. Можна пограти на УКУ-крафті.

Facts: a tsunami floods low coasts; a tornado pulls in anyone outdoors within 16 blocks; magma bombs excavate craters; a ship wheel turns a build into a custom ship, from the Age of Diamonds in Countries `8d9efdb` (weather README, World events). Shots from V01, V03, V04, V17, G6, S2.

## S7 Риба

> Якщо вся країна ловить рибу на одному причалі, риби там дедалі менше. Тому ти йдеш за шістдесят чотири блоки, і там знову клює. Але ти витягаєш пляшку, а в ній морська карта. Тож ти пливеш за скарбом сотні блоків. Ти пірнаєш на дно, а там ціла скриня! Ти везеш скарб додому. А друзі тим часом виловили всю рибу й на новому місці. Можна пограти на УКУ-крафті.

Facts: fish stock is kept per 64-block cell and runs down; a message bottle holds a sea chart that leads to a sunken coffer 250 to 900 blocks away. Shots from V11, V12, G5.

## S8 Парасоля

> Якщо в тебе є парасоля, ти можеш стрибнути з вежі й не розбитися. Ти м'яко сідаєш на траву. Під нею сухо в дощ і не пече сонце в пустелі. Але друг стрибає без неї. Тому ти робиш парасолі всім. І вся країна стрибає з вежі. Але внизу на них уже чекає торнадо. Можна пограти на УКУ-крафті.

Facts: an umbrella in either hand slows a fall and counts as a roof for rain, snow and sun (weather README, Gear). Shots from V07, V04.

## S9 Червоний місяць

> Якщо місяць стає червоним, лягати спати пізно: ліжко не працює. На село вже йдуть чудовиська, і кожні двадцять секунд їх більше. Серед них навіть відьма. Тому ти тікаєш до хати. Але вони вже з усіх боків. Тож ти лізеш на дах і чекаєш сходу сонця. І сонце сходить! Але його затуляє місяць. Це затемнення, і все починається спочатку. Можна пограти на УКУ-крафті.

Facts: in a blood moon beds don't work, monsters arrive every 20 seconds near each player and it ends at sunrise; an eclipse rolls as the day begins (weather README, Sky events). Shots from V05, V06.

## S10 Метеорит

> Якщо вночі з неба падає метеорит, ти біжиш до нього. Бо в кратері лежить скарб: золоті самородки, аметист, а часом і метеоритне залізо. Тому ти копаєш глибше й шукаєш незерит. Але падає ще один, великий. І кратер уже горить. Тож ти тікаєш до моря, а вони падають і туди. Можна пограти на УКУ-крафті.

Facts: meteors fall only at night; loot is nuggets, amethyst and rarely a netherite scrap, meteoric iron in 35% of craters; a great meteor sets its crater on fire; meteors that hit water burst into steam. Shots from V02.

## S11 Рожева вода

> Якщо кинути в рожеву воду чарівну книжку, чари зникають. Тому ти кидаєш туди діамантове кайло, і воно розпадається на діаманти й палиці. Але прокляття ця вода не забирає. Тож ти хочеш знати, що вона зробить із тобою. Ти заходиш сам, і тебе викидає просто в небо. Можна пограти на УКУ-крафті.

Facts: shimmer washes enchantments off, takes crafted items apart into their ingredients, leaves curses, and lifts out anyone who walks in (items README, Shimmer). Shots from V08.

## S12 Сезони

> Якщо влітку в тебе повне поле пшениці, не радій. Бо за кілька днів дерева жовкнуть. Тому ти ховаєш хліб на зиму. Потім замерзає море, і човен стоїть. Пшениця надворі не росте. Нарешті весна! Ти виходиш надвір і послизаєшся. А дерево вже знову зелене. Можна пограти на УКУ-крафті.

Facts: four seasons of 8 Minecraft days; shore water freezes in cold belts; wheat doesn't grow outdoors in winter; spring rain makes the ground slippery (weather README). Shots from V14, G2.

## S13 Краби

> Якщо за тобою пляжем женуться краби, ти тікаєш. Але приходить краб-діджей, і всі краби починають танцювати. Тому ти теж танцюєш серед них. Але твій друг не любить музику. Він б'є діджея. Музика стихає, і краби знову біжать за тобою. Можна пограти на УКУ-крафті.

Facts: crabs within 16 blocks of a Rave Crab stop fighting and dance; when it dies they go back to normal (mobs README). Shots from V19, G3.

## S14 Зоопарк

> Якщо тобі набридло ходити, ти приручаєш барана. Він застрибує навіть на стіну. Але в пустелі ти береш бігуна. Далі море, тож ти годуєш черепаху і пливеш на ній. На півночі сніг, тому там ти їдеш на мамонті. Але в печеру мамонт не влізе. Тож туди ти їдеш на саламандрі. Тепер у тебе цілий зоопарк. А хата одна. Можна пограти на УКУ-крафті.

Facts: the Cragleap Ram, Sandrunner, Isleback Turtle, Woolly Mammoth and Great Salamander are mounts tamed the vanilla way. The wiki page Mounts still says they aren't on the server yet: check the live server before posting. Shots from G4, G2, G3.

## S15 Друг

> Якщо друг вступає у твою країну, спершу він новачок. Але він просить більше, і ти робиш його шляхтичем. Тепер він виганяє людей, приєднує землю і бере діаманти зі скарбниці. Тому ти забираєш титул. Але діаманти вже в нього. Тож наступному другу ти ховаєш ключ. Можна пограти на УКУ-крафті.

Facts: a Rookie has no permissions; a Noble may invite, kick, promote, claim and withdraw (Countries `config.yml`, `ranks`). Shots from P05, G7.
