# The Lost Vault: Crownbearer

Travel the kingdom on foot, tame beasts and fight or befriend its guardians. Your promises can change the ending. Both downloads include the game, artwork and music for offline play.

**New in this update** — Press **F9** after the introduction to visit [Rowan’s Yard](#rowans-yard), where you can mine, grow crops, forge gear and make potions and scrolls. Press **Tab**, then **3** to compare [suggested levels on the illustrated map](#map-and-suggested-levels).

| Platform | Download | First launch |
| --- | --- | --- |
| Windows 64-bit | **[Crownbearer.exe](https://raw.githubusercontent.com/RChen-07/The_Lost_Vault-Crownbearer/main/Crownbearer.exe)** · 22.5 MB | Open the executable. |
| macOS 11+ · Apple silicon and Intel | **[Crownbearer-macOS.zip](https://raw.githubusercontent.com/RChen-07/The_Lost_Vault-Crownbearer/main/Crownbearer-macOS.zip)** · 41.2 MB | Extract the ZIP in Finder, then open **Crownbearer.app**. |

If a download doesn't start, open the [Windows file](./Crownbearer.exe) or [Mac file](./Crownbearer-macOS.zip) on GitHub and select **Download raw file**.

> [!WARNING]
> **The downloads are unsigned.** Windows may show “Unknown publisher” or a [SmartScreen warning](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation). The Mac app has no Apple Developer ID signature or notarization, so [macOS may block it](https://support.apple.com/en-us/102445). Check the download before running it.

**Mac preview.** The package contains separate Apple silicon and Intel runtimes. Its structure, native library paths and shared game code were checked on Windows. Native Mac startup, sound and display still need verification. To test on a Mac, leave **Test Crownbearer.command** beside the app and open it. It runs an automated check in a temporary profile. A successful run prints **PASS**. Open the app normally to check graphics, controls and music.

<details>
<summary>Check the downloads with SHA-256</summary>

Run the command for your system in the download folder. Compare the result with the value below it. If the values differ, leave the file closed and check the release version. A checksum confirms a file match. It does not verify publisher identity.

**Windows PowerShell**

~~~powershell
(Get-FileHash -Algorithm SHA256 -LiteralPath .\Crownbearer.exe).Hash
~~~

`6F3CD4DD6C9C1CB99CBD067E9EF60111B7F3E41B132D48EB7C9E44B633213A5A`

**macOS Terminal**

~~~sh
shasum -a 256 Crownbearer-macOS.zip
~~~

`0951c96c7c4980d06e00eb04809ff61aeb1cb6a60199389a3a68ec8dc7d39e59`

</details>

[Your first ten minutes](#your-first-ten-minutes) · [Crafting and farming](#rowans-yard) · [Map and suggested levels](#map-and-suggested-levels) · [New adventures](#the-river-remembers) · [Controls](#controls) · [Saves](#saves-and-play-history)

## Language · 语言 · 語言

**English** · Click **F4 简体中文** in the upper-right corner of the title screen, or press **F4** at any time to cycle through English, Simplified Chinese and Traditional Chinese. You can also use the last row of **F10 → Language**. On some Mac keyboards, hold **Fn** with the function key.

**简体中文** · 点击标题画面右上角的 **F4 简体中文**，或按 **F4** 在英文、简体中文和繁体中文之间切换。也可以按 **F10**，在最后一行 **语言** 中选择。游戏会记住你的选择。

**繁體中文** · 點選標題畫面右上角的語言按鈕兩次，或按 **F4** 在英文、簡體中文和繁體中文之間切換。也可以按 **F10**，在最後一行 **語言** 中選擇。遊戲會記住你的選擇。

The game remembers your choice across restarts. Switching languages keeps the current battle, dialogue and saves intact. On-screen key names match the keyboard. Both downloads include the Chinese text and a subset of Noto Sans CJK under the SIL Open Font License. The Chinese text was revised from an offline translation draft. Traditional Chinese uses OpenCC with additional wording and punctuation edits.

| Where to start | 简体中文 | 繁體中文 |
| --- | --- | --- |
| First Steps | 在标题画面按 **F1** 进入新手教学。练习不会影响存档。 | 在標題畫面按 **F1** 進入新手教學。練習不會影響存檔。 |
| Quest directions | 在王国按 **L** 查看任务，按 **Tab** 打开地图。按 **G** 定位目标，沿金色路线前往旗帜处。 | 在王國按 **L** 查看任務，按 **Tab** 開啟地圖。按 **G** 定位目標，沿金色路線前往旗幟處。 |
| Suggested levels | 在王国地图按 **3**。选中地点，对比「建议等级」和「你的等级」。绿色表示不高于你，黄色表示高 1–2 级，红色表示高 3 级或以上。 | 在王國地圖按 **3**。選取地點，比較「建議等級」和「你的等級」。綠色表示不高於你，黃色表示高 1–2 級，紅色表示高 3 級以上。 |
| Sealed roads | 选择封闭地点，按 **Enter** 查看钥匙或守卫的位置。用滚轮缩放，拖动地图查看周边，按 **0** 复位。 | 選取封閉地點，按 **Enter** 查看鑰匙或守衛的位置。用滾輪縮放，拖曳地圖查看周邊，按 **0** 重設。 |
| Combat | 在荒野之路按 **J** 斩击，命中后恢复专注。按 **K** 消耗专注施法。 | 在荒野之路按 **J** 斬擊，命中後恢復專注。按 **K** 消耗專注施法。 |
| Fishing | 按 **Space** 抛竿。按住让渔网右移，松开让它左移。尽量把鱼留在网里。 | 按 **Space** 拋竿。按住讓漁網右移，放開讓它左移。盡量把魚留在網裡。 |
| Promises | 标有“归心”或“誓约”的回答会影响结局。 | 標有「歸心」或「誓約」的回答會影響結局。 |

## Rowan’s Yard

Press **F9** in the kingdom after the guided introduction, or walk to the sign southeast of **Rowan Cottage** and press **E**. If the new-control tip appears, press **Enter**. Walk to a station and press **E**, click its sign or press **1–6** to walk there. **Esc** backs out one step. Leaving the courtyard takes you back to your original position.

**First craft** — Press **2** in the courtyard. Click the ripe herbs in the upper-left bed to harvest them. Press **Esc**, then **4** for Alchemy. Select Health Potion and press **Enter** to spend two herbs. **Q** drinks a potion while exploring. In turn-based combat, press **4** for Items.

| Sign | What to try |
| --- | --- |
| **1** Mine | Walk to a vein. Press **E** to start, then **E** or **Space** when the marker reaches green. Gold grants a bonus. Two misses trigger assistance. Clear any three veins to open the lift to Cinder Hollow. Both floors replenish while you explore. |
| **2** Garden | Choose **1** Herb, **2** Flax or **3** Bloom. Press **E** to plant, water, then harvest. Water in the green zone for an extra crop. Refill at the well. Harvest all three varieties and visit the windmill to irrigate the six beds automatically. Seeds are free. Watered crops take 12, 18 or 26 seconds of active play. |
| **3** Forge | Use **Left / Right** or **Tab** to switch between Weapons, Upgrade and Armor. **Up / Down** chooses a recipe. **Enter** crafts, **R** equips owned gear, and **PgUp / PgDn** turns pages. |
| **4** Alchemy | Brew health potions, focus tonics, firebombs, frost flasks and elixirs. Herbs use the same stock as mint gathered in the kingdom. |
| **5** Scribe | Combine flax with other materials to make Iron Ward, Rift and Spring scrolls. Use them in battle with **4** then **5**, **7** or **8**, respectively. Rift breaks armor and increases damage taken by 25%. Spring adds 12 shield and regenerates 6 HP per turn for four turns. |
| **6** Orders | Deliver supplies to five customers for gold. Completing all five doubles the output of health potions and focus tonics for this journey. |

**Missing an ingredient?** Click its source in the recipe or press **Enter** to visit the first missing source. The garden preselects the right seed. **Esc** returns to that exact recipe. If an order calls for a scroll, you can go from the order to the scribe, collect flax, make the scroll and return to the order the same way.

**Equipment** — Forge a Hunter’s Bow, Ember Staff, Frostbite Spear or Guardian Axe. Upgrade any owned weapon three times for +2 attack per rank, shared with the Listening Forge. Each Reed, Sun or Moon armor piece adds 3 starting shield. Complete a suit to unlock regeneration, extra Crown Charge or a spark, respectively. Reinforce the finished suit three more times for 2 additional shield each, up to 15 starting shield from the suit. Switch suits with **A** in the bag. Weapon ranks, armor and linings carry into New Game +.

**简体中文**　在王国完成新手引导后按 **F9** 进入罗温工坊，也可在罗温小屋右下方的招牌前按 **E**。点击招牌或按 **1–6** 前往矿洞、农田、锻造台、炼金台、卷轴桌或委托板。先去农田收获左上角成熟的药草，再到炼金台按 **Enter** 调制生命药水。缺材料时点击对应的来源，按 **Esc** 回到原配方。锻造台用左右键切换武器、强化和防具，**R** 装备。战斗中按 **4**，再按 **5 / 7 / 8** 使用护盾、破甲或回春卷轴。

**繁體中文**　在王國完成新手引導後按 **F9** 進入羅溫工坊，也可在羅溫小屋右下方的招牌前按 **E**。點擊招牌或按 **1–6** 前往礦洞、農田、鍛造臺、煉金臺、卷軸桌或委託板。先去農田收穫左上角成熟的藥草，再到煉金臺按 **Enter** 調製生命藥水。缺材料時點擊對應的來源，按 **Esc** 回到原配方。鍛造臺用左右鍵切換武器、強化和防具，**R** 裝備。戰鬥中按 **4**，再按 **5 / 7 / 8** 使用護盾、破甲或回春卷軸。

## Map and suggested levels

Press **Tab** in the kingdom, then **3** to show the suggested level for each remaining guardian. Hover over a landmark or use the arrow keys to compare **Suggested level** with **Your level**. You can inspect a sealed area before unlocking it.

| Marker | How the encounter compares with your level |
| --- | --- |
| Green | Your level or lower |
| Gold | 1–2 levels higher |
| Red | At least 3 levels higher |

On a first **Heroic** journey with default attack patterns, aim for **level 1** in the Courtyard, **2** in the Archivist’s Library, **3** in the Royal Armory, **6** in the King’s Crypt and **12** in the Crown Sanctum. These are recommendations. Difficulty, boss pattern settings and New Game + can change them. The risk assessment also considers your weapon and remaining health.

- **1** shows landmarks, **2** highlights quests, **3** shows levels and **4** shows resources. **G** finds your current objective. **F5** opens map notes.
- Use the wheel or **+ / −** to zoom. Drag to pan. Press **0** to see the whole kingdom again.
- When a road is sealed, read the requirement in the side panel. **Enter** on **Show on map** selects the key or guardian you need and leaves your current quest intact.
- **Enter** on an accessible destination sets a walking route or fast travels to a safe, visited location. **R** pins a walking route even when fast travel is available. In the field, hold **Ctrl** to follow the trail.

## Your first ten minutes

**On the title screen**, choose an empty slot with **1–3**, then press **Enter**. Choose a lineage with **1–4**. Royal Vanguard has extra protection. Choose Adventurer with **Left / Right** for gentler battles. Leave permadeath off while learning. Press **Enter** to embark.

With no previous saves, **Guided start** is on. **F5** on the lineage screen switches between Guided start and Free start. In the field, **F5** opens the guide. The gold panel at the bottom shows one step at a time.

| Step | What to do | What to look for |
| --- | --- | --- |
| 1 | Walk with the arrow keys or **WASD**. | After talking to Vance, find the stone plaque on the left side of the road. |
| 2 | Tap **Space**. | You dash in the direction you face. |
| 3 | Release the movement keys and hold **Ctrl**. | The hero follows the gold dots around obstacles. Release Ctrl to stop. |
| 4 | Press **E** beside the plaque. | Read the inscription. If a dialogue box opens, press **Esc** to close it. You can use E on people, chests and fishing spots too. |
| 5 | Press **Tab**, then **3** to check suggested levels. Press **Esc** to return. | A mint arrow marks your position. The gold trail leads to the flag. Red roads need a key or a guardian encounter. |
| 6 | Press **L** and choose a tale. | Try **A Horse for an Apple**. Press **Enter** to track it or **Esc** to keep the Crown quest. |
| 7 | Open **I** to inspect your bag. | Close it with **Esc**. On the road, **Q** drinks a health potion. |
| 8 | Open **K**. | Select a skill and check its cost. **Enter** learns a rank. **Esc** closes the tree. |
| 9 | Open **N** for Mara's clues. | Return with **Esc**. Other field commands now have one-time tips. **Enter** tries the command. **Space** skips future tips. |

Want to explore immediately? Press **F5**, then **Space** during the guided steps. Returning heroes keep full access. **F1** opens six separate practice lessons and leaves your adventure progress alone. Keys change by context. For example, **K** opens skills in the kingdom, jumps during a dodge wave and casts spells in a Wild Roads duel. **F10** lets you change key bindings or enable assisted timing.

### Find a quest or pick a route

1. In the kingdom, press **F5** then **Up** once to reach **Choose an adventure**. Pick a numbered trip. For ordinary side quests, use **L** and **Enter**. Tracking a new tale clears your previous manual pin.
2. Check the strip at the bottom for the direction and name of the next room. **Hold Ctrl** to follow the trail to the marked exit and then the target. Walk the last steps toward a guardian yourself. **E** interacts with objects or people.
3. For a custom route, open **Tab**, select a destination with the arrows and press **R**. Select a secured place with **Enter** for fast travel. To write a personal note, select the place with the arrows and press **F5**, **Enter**. Type your note and press **Enter** again. A pink dot marks a saved note. Editing it to be empty clears it.
4. In **F5 → Display & dialogue**, choose text speed, high-contrast shapes for attack warnings and route markers, or hide the dotted trail. The guide pauses gameplay. **F8** opens photo mode in the kingdom. Use **+ / −** to zoom, arrows to pan, **Tab** to change filter and **Enter** to save a PNG in the **Photos** subfolder of your save folder.

### 新手路线 · 新手路線

**简体中文**　在标题画面按 **1–3** 选择空存档，按 **Enter** 进入角色选择。第一次游戏会自动开启新手引导。和万斯交谈后，按屏幕下方的提示操作。先用方向键移动，按 **Space** 冲刺。松开方向键，按住 **Ctrl** 跟随金色路线，到石碑旁按 **E**。接下来依次用 **Tab** 看地图、**L** 追踪任务、**I** 看背包、**K** 学技能、**N** 查看渡船笔记。每次按 **Esc** 返回。想直接探索，可在引导期间按 **F5** 再按 **Space**。

**繁體中文**　在標題畫面按 **1–3** 選擇空存檔，按 **Enter** 進入角色選擇。第一次遊玩會自動開啟新手引導。和萬斯交談後，跟著畫面下方的提示操作。先用方向鍵移動，按 **Space** 衝刺。放開方向鍵，按住 **Ctrl** 跟隨金色路線，到石碑旁按 **E**。接著依序用 **Tab** 看地圖、**L** 追蹤任務、**I** 看背包、**K** 學技能、**N** 檢視渡船筆記。每次按 **Esc** 返回。想直接探索，可在引導期間按 **F5** 再按 **Space**。

| 入口 | 简体中文 | 繁體中文 |
| --- | --- | --- |
| **F5 → ↑ → 1** | 追踪《第三十二张船票》，在翠鸟浅滩东北角寻找蓝衣人。 | 追蹤《第三十二張船票》，在翠鳥淺灘東北角尋找藍衣人。 |
| **F5 → ↑ → 2** | 前往灯火小屋，和伙伴一起参加接力赛，照料小猫头鹰。 | 前往燈火小屋，和夥伴一起參加接力賽，照料小貓頭鷹。 |
| **F5 → ↑ → 4** | 追踪坐骑任务。带一颗玫果给皮普，完成后按 H 骑乘。 | 追蹤坐騎任務。帶一顆玫果給皮普，完成後按 H 騎乘。 |
| **F5 → ↑ → 5** | 取消其他路线，继续王冠主线。 | 取消其他路線，繼續王冠主線。 |
| **F6** | 探索灯河。按 Tab 标记地点，R 潜水，H 骑月鹭飞行。 | 探索燈河。按 Tab 標記地點，R 潛水，H 騎月鷺飛行。 |
| **F7** | 打开传承工坊。左右键换页，上下键选择，Enter 确认。 | 開啟傳承工坊。左右鍵換頁，上下鍵選擇，Enter 確認。 |
| **F8** | 进入拍照模式。方向键移动镜头，Tab 换滤镜，Enter 保存。 | 進入拍照模式。方向鍵移動鏡頭，Tab 換濾鏡，Enter 儲存。 |
| **B → D / G** | 标题画面按 B 进入试炼工坊。D 接每日委托，G 扮演守卫。 | 標題畫面按 B 進入試煉工坊。D 接每日委託，G 扮演守衛。 |

**任务指引**　按 **L** 选任务，按 **Enter** 追踪。底部显示下一站和目的地。松开方向键，按住 **Ctrl** 跟随路线。到了目标附近按 **E** 互动。若道路封闭，按 **F5** 查看需要的钥匙或守卫。

**任務指引**　按 **L** 選任務，按 **Enter** 追蹤。畫面下方會顯示下一站和目的地。放開方向鍵，按住 **Ctrl** 跟隨路線。到了目標附近按 **E** 互動。若道路封閉，按 **F5** 查看需要的鑰匙或守衛。

## The River Remembers

- **The Thirty-Second Ticket.** A man who looks like Vance waits in northeast Kingfisher Ford. Press **E** beside him. Follow the silver ripple, watch the timing cues and take the ticket to Bellwick. Your testimony and the people you help can open a third ending. Return after the rescue to see how the town changed.
- **Lanternwater.** Step up to the little sailboat at Kingfisher Ford or Marigold Port and press **E**, or press **F6** in the field. Walk into the water to board a skiff. Use **Tab** and click a destination. **R** dives or surfaces and **H** calls the moon heron. Use **E** by a dock to disembark. **Esc** cancels an activity or returns to your departure point. Your next visit resumes river progress.
- **People and places.** Search three archaeological sites for evidence, attend the castle hearing and choose how to tell the story. Get to know Mira or Orin, share river pearls and meet at Willow Chapel. Try seasonal fishing, stock the aquarium, run the tea house, play bells, race Finnick or explore the submerged ruins. Three Dice Hall uses in-game gold only. Look for a meteor at the eclipse. Return after a Crown ending for another rescue.
- **Lantern Lodge.** Enter the small lodge in Ember Camp or Fellowship Dell. Walk or click to approach a friend. Use **E** to talk and **R** to invite or rest a companion. Start a relay at the bell. Station your partner on pad 1 with **E** and reach pad 2. The first three victories raise an owl. At the nest, choose a Sun owl for shield or a Moon owl for Focus.
- **Legacy Atelier.** Press **F7** from the kingdom, bag, skill tree or hero record. Use **1–6** to switch pages, arrows to select and **Enter** or **R** to act. Choose Necromancer, Dragon Knight, Samurai or Beastmaster as you level up. At level six, equip a second path. Resolve two eligible encounters with a weapon to awaken it. Try **/** on the Arsenal page to search weapons. Develop allies, breed mounts for inherited bonuses, change your look and save up to three builds. Foals give bonuses to your existing mount. Combat path bonuses apply in turn-based fights.
- **Battle objectives.** Lure the Tide Mother's tentacles into both anchors to free the ferry. For the Hour Heron, let your delayed echo stand on one clock while you reach the other. Read each boss's objective before the first wave. After defeat, **Y** reviews the last recorded dodge wave. **Enter** rehearses it in isolation.
- **Trial Forge.** At the title press **B**. Press **G** to control one of eight guardians. Press **C** to enter a ten-digit practice code. It reproduces the setup and order, while attacks can still vary. The blue trail shows your best local route. Press **D** for three daily Crown Contracts. Complete two waves under special restrictions and collect the pink pearls. **Tab** on the board opens your seven-day medal cabinet. Contracts rotate at midnight UTC and work offline.

## More updates

- Chinese quest prompts now name the destination and the task. Combat previews show the enemy’s next move and the lower damage estimate when Chill applies.
- The [Ability Tree](#ability-tree-and-fusions) shows the path to each skill, what a rank adds and which upgrades you can afford. Rank three opens a choice between two gifts per skill.
- Battle cards show the fusion your next spell will trigger. Five new combinations bring the total to ten effects. Healing Light now clears Burn, Poison and Weakened.
- **C** in the kingdom opens the illustrated Hero Record. Check your equipment, stats, exploration and current goal. Jump to skills or inventory from there.
- Health, Focus and Crown Charge values have space beside their bars. Buffs wrap onto separate lines. Long journal entries have pages, and you can inspect equipment perks before equipping items.

## Start playing

A fresh profile shows **Begin Journey** and three empty slots. Press **F1** to try six short lessons. On Mac, you may need **Fn** with a function key. Press **B** at the title to try a boss challenge. For your first hunt, finish or skip the guided steps and press **F2**. Confirm the first-use tip with **Enter** if it appears. Hold **Ctrl** to reach the smoking footprints, then press **E**.

1. Press **Enter** to continue or start. **1–3** select a slot and **N** starts a new journey. Choose a lineage and press **Enter**. Finish the opening conversation.
2. Walk with **WASD** or the arrow keys and use **E** to interact. Press **Z** on the field to visit Cairn Valley. The guild door is directly north. Press **T** on the title screen for practice battles that leave your campaign alone.
3. Press **F10** for language, display size, control bindings, combat speed, assisted timing, contrast and reduced flashes. **F11** toggles fullscreen. **M** mutes the game. Drag a window edge to resize. The picture keeps its shape, and clicks in the black bars are ignored. This guide uses the default keys. The main field and battle controls show your new keys when you rebind them.
4. To try a gamepad, use the left stick or D-pad, **A** to interact or confirm and **B** to go back. **Back / Select** opens a grid of commands, including numbers for multiple-choice replies. In dodge waves try **A** to dash, **X** to slash, **Y** to jump, and the shoulder buttons for reflect and arts. Controller layouts can vary.

## Saves and play history

A new profile starts with empty slots and no previous records. Your own saves from the last Windows update remain available. The game ignores saves beside the executable. It stores your slots, backups, settings and Storm Run record in your account's save folder. Daily medals and practice trails stay on this computer in `crown-contracts.json` and `trial-paths.json`. The downloads contain no player history.

| System | Save folder |
| --- | --- |
| Windows | `%LOCALAPPDATA%\Crownbearer\Adventures` |
| macOS | `~/Library/Application Support/Crownbearer/Adventures` |

To move a journey, close the game on both computers. In File Explorer or Finder's **Go to Folder**, open the matching location. Copy the chosen slot (`savegame.json`, `savegame-2.json` or `savegame-3.json`) and its matching `.bak` file if available. Use an empty slot and keep the originals. Earlier Windows versions saved directly under `%LOCALAPPDATA%\Crownbearer`.

## Ability Tree and fusions

Press **K** in the kingdom or valley. The three diamonds below each skill show its rank. A green plus means you can invest. A lock means a prerequisite is missing.

| Action | How to do it |
| --- | --- |
| Inspect without spending | Click a skill or navigate with the arrows. Compare all three ranks. Base damage comes before critical hits, armor and other combat effects. |
| Learn or upgrade | Press **Enter** or click the gold button to spend one point. On a locked skill the button takes you to the first missing prerequisite for free. **1–8** spend directly on the numbered skill. |
| Change your build | **R** refunds one rank. Refund dependent skills first. The rank your lineage gives you at the start stays with you. |
| Choose a gift | At rank three, click either gift or press **Enter** to switch. Your first gift activates automatically. You can change it for free. |
| Find a fusion | Press **Tab** and click a recipe or use its number to inspect a skill. **Esc** returns to the tree. |
| Cast in battle | Select **2** for Skills. The first cast primes a fusion. The second, different skill triggers the effect shown on its card. The order of the two spells doesn't matter. |

**Try this first.** Start as a Royal Vanguard. Power Strike is already learned. Spend your two points on Whirlwind and Ember Bolt. Cast those two skills together to clear wisps, break armor and set the foe alight.

<details>
<summary>Eight skill pairs to try</summary>

| Pair | Fusion | Effect |
| --- | --- | --- |
| Ember Bolt + Frost Nova | Steam fracture | Stun once and expose the enemy for three turns. |
| Power Strike + Guardian Oath | Iron verdict | Stun the enemy and gain 20 shield. |
| Solar Flash + Shadow Step | Eclipse | Gain two sparks and 20 Crown Charge. |
| Healing Light + Frost Nova | Winter balm | Restore 12 Focus and guard for two turns. |
| Whirlwind + Ember Bolt | Firestorm | Clear wisps, break armor and burn the foe for four turns. |
| Guardian Oath + Solar Flash | Dawn choir | Gain 24 shield and three turns of regeneration. |
| Healing Light + Shadow Step | Moonwell | Restore 16 Focus and gain a spark. |
| Power Strike + Whirlwind | Gale blade | Clear wisps, break armor and expose the enemy. |

Other pairs can also trigger Gale blade, Life weave or Falling star. Look at the skill cards after your first cast.

</details>

## Using your bag

Press **I** while exploring. Use **Left** and **Right** to browse weapons or **Tab** for the next page. Equip a weapon with its number key. **S** sorts by damage, including upgrades. For a large collection, use **Page Up** and **Page Down** to browse keys and relics, or click the page indicator.

Press **G** to cycle accessories. Switching between accessories can change your maximum health and focus. It won't refill them. The message below the bag shows how much a potion or tonic restores. Look in the same place for purchase and skill upgrade results.

## Choosing a fight

- **F3** finds an undefeated guardian you can reach in the kingdom or on the Wild Roads. It looks for a fight at or below your level first and warns you if only tougher targets remain. Hold **Ctrl** to follow the marked route. You can also click **Find a fight** on either **Tab** map.
- **Check the suggested level** above the guardian or on the map. For example, on a first Heroic journey the Cinder Rat is suggested for level 1 and the Ash Wyrm for level 10. These are estimates. You can take on either fight as soon as you reach it. Difficulty, boss settings and New Game + can change the estimate. The separate risk label accounts for your current level, weapon and health.
- **V** in the kingdom opens the bestiary to the local guardian. Check its attack, rewards and dodge tip before touching it. On the Wild Roads, press **Y** to challenge the guardian. The hunt board and field book list suggested levels for the four hunts.
- **Look before accepting a challenge.** Cairn Valley and Far Reach prompts show estimates for nearby fights. Far Reach dialogue choices that start a duel also show the risk. A new rift draws its first guardian at random when you enter.
- **Prepare for tougher fights.** Nearby kingdom guardians can prompt you to heal, spend skill points or check a stronger weapon you already own. Open your bag with **I** and press **S** to sort weapons by damage including upgrades.
- **After a defeat**, check the tip below your results. Use **F1** to practice defense and **Esc** to return to those results. **Enter** continues from the last playable save when available. Iron Oath rules still apply. If the rangers rescue you on the Wild Roads, watch for a reminder of the foe and how to defend yourself.
- **To quit**, press **Esc** on the field, at the title or on a results screen. Choose **Save & quit** or **Quit game** with the mouse or arrow keys and **Enter**. Pressing **Esc** again goes back. You can also close the game window.

## First Steps

Select **First Steps** on the title screen or press **F1** in the prologue or while exploring. Pick a lesson with the mouse, or use **Page Up** and **Page Down** to switch. **Backspace** retries a lesson. **Enter** advances after you finish. **Esc** or **F1** returns to the screen you left. Practice pauses your adventure and leaves your inventory, saves and records alone.

| Lesson | What to try |
| --- | --- |
| Meet Vance | Walk into the merchant's circle and press **E** to talk. |
| Find a route | Open the kingdom map with **Tab**, select Kingfisher Ford with **Down**, pin it with **R** and hold **Ctrl** to walk. |
| Twin Cut | Choose **1** to attack. Tap **Space** as the gold bar crosses each green band. Missed beats repeat automatically. |
| Defend | Press **Space** to dodge the first ember, then **F** to reflect the next one. Watch the green ring. |
| Wild Roads | Use **F2** and **Y**, grapple with **R**, strike with **J**, cast with **K**, then offer mercy with **2**. |
| Fishing | Hold **Space** or the mouse to move the net right. Release to drift left. Your first practice fish swims slowly and has no time limit. |

**At a fishing spot**, press **F1** to pause a cast or derby and jump straight to Fenn's lesson. Return to the same fish with the same time left. Real catches have a 12-second limit. Each cast mixes glides, bursts, pauses, feints, turns and zigzags. Watch the direction arrows before the fish accelerates. Different species favor different moves. Craft a braided line at a workshop to widen the net.

## Age of Beasts

### A first hunt

After finishing or skipping the guided steps, press **F2** in the field. At the Broken Gate, hold **Ctrl** to reach the smoking footprints. Press **E**, then **1** to follow Cinderwake. From an existing journey elsewhere, open **N** and press **Enter** on the first page to see the ranger's board.

1. Follow the trail with **Ctrl**. Use **E** at each marker, including tunnels. Unlock sealed roads in the kingdom. On the road map, **Tab**, arrows and **Enter** pin a destination. **T** on the map restores the hunt pin.
2. In the ambush, whittle the beast down until its crest shines gold. Get close and press **R** to break its armor. Follow the tracks and borrow a mount for the chase.
3. Win the last fight and choose the beast's fate. Release it to protect an outpost, tame it for a combat ally or take its fang for extra damage. A damaged outpost needs one bar of metal. The board also lists Salt Widow, Thunderquill and The Lost Hour.

### Real-time combat and travel

The Wild Roads connect all 61 original destinations. **E** at a settlement takes you into its original scene for quests, conversations and turn-based encounters. **F2** returns to your departure point. The roads also have three hidden settlements of their own.

| Control | On the Wild Roads |
| --- | --- |
| **Y** | Challenge a guardian in real time at a red diamond. Victory counts in the campaign. **1** finishes the fight and **2** offers mercy. |
| **J**, **K**, **X** | Strike, cast with your class bonus or switch weapons. Blows restore Focus. Mix attacks to build rank and avoid counters. |
| **Space**, **F** | Dash through an impact to regain breath, or face the attacker and tap **F** just before impact to parry. |
| **R**, **C** | Grapple a beast or hook ring. Spend 40 charge on a joint strike with a traveling ally, tamed beast or party member. |
| **Q**, **Backspace** | Drink a potion or flee. An Iron oath prevents retreat during a fight. |
| **H**, **I**, **V** | Ride a mount, open your bag or switch to quiet roads to avoid automatic encounters. |
| **B**, **P** | Pitch camp to rest, cook or hear a companion's story. Pause with **P**, then use **T** outside combat to save and return to the title. |

Use the terrain. Drop a pillar near an enemy for a stun, ignite a grove with **K**, or cut a bridge to wipe out incoming projectiles. Staying close too long invites a reversal. Watch for wolves joining a fight. Your relationships can turn an ambush into a rescue.

Open **N** and turn pages with the arrows. The field book keeps hunt progress, sketches, builds, treasure maps and a travel log. Use **L** beside wildlife or during combat to sketch it. On the build page, **1**, **2** and **3** cycle your element, talent and curse. A weapon takes a path after three qualifying victories. Duelist raises cut damage, Oracle strengthens spells and lowers their cost, and Keeper adds shield and healing.

### Off the main road

- **Hidden cities**. Pull the chain with **R** at the Minnow Pier waterfall, strike the cracked wall with **J** in Fellowship Dell and clear the Windcup climb to open the lift. A blizzard freezes the lake and a thunderstorm powers the lift early. Floods and sandstorms reveal other crossings.
- **Sky trails**. Look for the trail at Clover Downs, Windcup Downs and Saltwind Bluffs. Move with **A/D** or the arrows. Press **Space** to jump or kick off a wall and hold it to glide. Use **R** to swing, then **Space** to launch. **Enter** retries and **Esc** leaves.
- **Expeditions**. Walk with Miri, Ivo, Lo or Paz to their camp. Keep an eye on the wandering Road Eater. Unprotected outposts can fall while you are away.
- **Ash echoes**. At the ranger's board, **5** posts a bounty and **6** toggles echoes of defeated guardians. Three hidden seals wake The Nameless in Fellowship Dell. Bring a shard and all three seals to the Drowned Bells for the Court of Ash.
- **Endless descent**. Look southeast of the Broken Gate. Between floors, go left to heal, right for a riskier fight with triple prize money, or south to bank your gold. A defeat costs your unbanked gold.
- **New Game ++**. The third journey changes encounters and opens another ferry story. Finish a hunt and bring the Night compass to Miri at the Broken Gate.

### Trial Forge and Cataclysm

Press **B** on the title screen for the Trial Forge. Click the arrows beside a setting, or use **Up** and **Down** to select it and **Left** and **Right** to change it. Pick a guardian, an optional second attacker, a hazard, pressure, starting phase and length. **Enter** starts the trial. Use **Esc** in the Forge to change weapons and lineage in the sparring hall. Three- and eight-boss runs carry health between victories and restore 35 HP after each win. Trials leave your adventure slots alone.

In the campaign, choose **Cataclysm** under **F10** and **Boss patterns**. Repeated dashes draw delayed strikes. Lingering in a corner draws blasts. Save stamina for a perfect dodge. During a Last Howl on the roads, dash through the ring going out and coming back, or face its center and parry each pass.

| Arena hazard | How to respond |
| --- | --- |
| Pinwheel | Cross a shrinking gap in the rotating rays or jump with **K**. |
| Afterimage | Keep clear of the shadow following your last steps. |
| Faults | Move away before the floor breaks. Jump over old cracks. |
| Riptide | Counter the shifting pull indicated by the white arrow. |
| Sky rafts | Stand on a moving raft or jump when the pulse hits. |
| Riposte | Face the incoming lance and tap **F**, or leave its path. |

## Tempest combat

**Storm Run** starts with **T** then **R** from the title screen. Survive eight different bosses on a shared pool of 16 lives. Each hit costs one life. The second half of the loop is enraged. The next loop adds final-phase hazards and longer waves. Clean streaks, near misses and returned shots add to your score. **Esc** pauses and **Q** retires during a wave. Your record lives in preferences, separate from the three adventure slots.

In campaign battles, open **F10** and use the arrows on **Boss patterns**. The automatic setting gives Adventurer the Classic patterns, Heroic the Fierce patterns and Nightmare the Tempest patterns. Choose Tempest or Cataclysm manually to keep your current character and raise the challenge. The independent Battle speed option goes up to 115%.

| During a fight | What to try |
| --- | --- |
| Aim with **V** in the action menu | Cycle through two parts and the body. Part strikes also deal half damage to the body. Breaking the first part stops extra volleys and pursuit. Breaking the second stops extra gates and shockwaves. You gain shield and charge for each break. |
| Dodge on **Fierce** or **Tempest** | Slip through the cyan gap or dash through a moving gate. Change direction after a volley lines up. Move away from the delayed markers along your path. A clean wave deals zero direct damage. Four or more hits hurt much more than on Classic. |
| Take the offensive | Slash a marked object with **J**. Ice slows hazards, grass burns and a bridge clears several hazards. Dash through a gate and press **J** during the counter prompt. Graze missiles to earn charge and a spark every third close call. |
| Launch with **C** | Spend two sparks once per fight on Skybound. Match the three **J**, **K** or **F** prompts and land with **Space**. Three successes bring a party member into the attack if available. Four stun the enemy. |
| Combine skills | Cast two different skills in succession. Try Ember Bolt and Frost Nova to stun and expose a weak point. This works separately from the rune combinations. |
| Decide the outcome | At the end of a main guardian fight or a Far Reach boss fight, **1** finishes the fight and **2** offers mercy. You can still try to resolve a dispute through conversation earlier. |

## Roads and crossings

- In the kingdom, open **Tab**, select a location with the arrows and press **R** to pin a walking route. Hold **Ctrl** to follow the gold trail, including turns around obstacles. Let go or steer to explore. **Enter** or a click travels to a previously secured destination. Locked doors still require their key or guardian.
- The kingdom retains room transitions. Look for mint circles on the atlas. Eight arches connect the kingdom and the Far Reach. Use **E** by an arch to cross. The eastern end of Cairn Valley also meets Waycross.
- Press **U** in the kingdom or valley to resume your last Far Reach position. **U** or **Esc** returns you from the Reach. Use **P** to pause there. **Tab** opens the regional map. Select a district and press **Enter** or click it to mark the center, or use the displayed **1-6** shortcut to mark an individual landmark. Hold **Ctrl** or the left shoulder button to follow the path. Press **E** on arrival.
- Walk freely between the 15 districts. Follow the roads to bridges or cross the ice in winter. The climbing trail on Rook Peak unlocks the sky causeway. Visit the wing keeper on Kite Isles for a kite. **Space** takes flight or lands once you have wings. The manta in Corsair Sound or Nera can get you into Pearl Below.

## The Far Reach

Start at the two standards in Waycross. Choose Reed or Copper, then go north to the dragon in Ash Nest. The next story clue appears on the map. The three travelers share equipment. Change heroes at the Waycross fire. The Crown starts with shield, Nera with extra Focus and Kest with extra charge.

| Destination | Who or what to look for |
| --- | --- |
| Thorn Keep | Invite a farmer or smith, raise the wall and defend your house. Upgrade the keep twice more to stop raids. Furnish the courtyard, rescue the settlement or drive out the raid captain. Your treatment of Rook affects the siege and the flight roost. |
| Waycross and the Gull Inn | Track Sio, Kael, Orr and the trader by their initials on the map. The three witnesses travel during the day and gather at the inn at night. Honest answers can turn into friendship or romance. A lie may reach Vell first. |
| Hearthfields and the Gull Inn | Draw water, time the seeds, wait eight seconds of field time and harvest at the east plot. Cook a meal for extra shield or press your luck at dice. |
| Hollowdeep, Copper Ward and Caldera | Mine metal, temper an ingot, follow the mountain tunnel and roll a weapon trait at the master forge. Win three battles with that weapon to awaken it. Reforging resets its progress. |
| Windcourse and Corsair Sound | Steer through five gates in the mounted race. Sink the three pirate ships to open Treasure Isle. Win the tournament and find the three shrines to unlock the Eclipse knight. |
| Glassgarden | Feed an egg from Ash Nest three times. Diet affects the hatchling. Raise two breeds to use the breeding pool, choose an active companion, dress up the sanctuary or brew tonics. |
| Pearl Below, Kite Isles and Copper Ward | Read the ledgers as Nera and ring the sky bell as Kest. Confront Vell. Return to the council at Thorn Keep. The four outcomes affect raids, trade or supplies after the vote. |
| The Other Dawn | Challenge the endless spire, or enter a randomized rift and choose a blessing after each victory. A defeat ends the rift and strips its temporary bonuses. Permanent rewards and records remain. Iron rules still apply. A second timeline opens after the council. |

**Guildmaster** unlocks the Tideglass weapon when you win all eight activities. Finish planting, mining, tempering, cooking, brewing, dice, racing and naval combat. Equip it in the bag. Press **J** on the upper notes and **F** on the lower notes as they cross the center. Completing a fight after using Skybound earns the Starfall medal and adds a star circlet at the Waycross stylist.

## Cairn Valley and the silent bell

Why did the flood bell make no sound when the river rose? The last boat had thirty seats. Thirty-one people made it to the pier. Find the passenger who went missing and decide whose account the kingdom will keep.

The valley scrolls as you walk. Twelve doors lead to locations you can explore on foot. **Tab** shows routes, excavation coordinates and the next story lead. Choose a door with the arrows and **Enter**, or click it. You can mark a route on your first visit and warp back after you have explored the destination and learned waystones. **Esc** backs out of a room. **Z** returns to the kingdom and remembers your spot in the valley.

| Where to go | Things to try |
| --- | --- |
| Wayfarer Guild | Meet Captain Arden, take contracts and return to collect the reward. Visit the lesson stand four times to learn **Left Shift** to leap walls, **Space** to glide over the ravine, swimming and waystones. Scout rank unlocks a second discipline. |
| The White Hart and Undercity | Hear Moss and Niko tell their sides of the flood. Your replies can cost you a companion or set up an ambush. Open the canal for a bridge and a shortcut to the Abyss. |
| Cairn Castle and Lark House | Choose a clinic or mill, recruit builders, restore three houses and help against night raids. Change your look, sleep until dawn or evolve your lineage at the mirror. |
| Roads and riverbank | Find Pipit near the guild and take her message to Linn. Venn buys and sells ore during the day. Follow the moving coordinates on the map during deliveries. Visit the seasonal fair for a daily tonic. |
| Hunter's Lodge and Museum of Rain | Borrow a trowel and find five gold crosses. Inspect the recovered objects at the museum. Look for the silver trail and track the Hart to uncover a hidden fight. |
| The Listening Forge | Bring ore to strengthen a weapon, bind a rune or craft armor. Visit the lost swords with a twice-forged weapon to give it a voice. Only one weapon can awaken per journey. |
| Wild Sanctuary | Tame a guardian after making peace or finishing a hunt. Play with it once a day or train with ore. A level-three companion assists every wave. Evolve a mount for more speed and a stronger lance. |
| The Gauntlet and Endless Abyss | Try the five-fight rush, practice targeting the Shield Company, or descend into rearranged floors. Find both keys and challenge each keeper. Leaving ends the descent and keeps your record. |
| Mirror Chapel | Relive the flood as young Sol. Read the museum clues, align three symbols and meet the voice beyond the mirror. Two endings are available on the first journey. A third requires New Game +, an earlier valley ending, all five finds and the Night Sun seal. |

In the valley **P** pauses for saving, **I** opens the bag, **K** opens skills, **J** opens the journal, **V** opens the bestiary and **C** shows status. **H** calls your mount, **B** cycles mounts and **Q** uses a potion. Answers can be clicked or selected with number keys.

### Combat additions

- **X** cycles weapons. On a multi-beat attack, hit the first beat and then press **X** to link a second technique into a Crosscut. Repeating the same weapon can trigger aimed blasts.
- **Q** changes your target in a group fight. Medics heal the leader. Sentries cut damage to the leader in half. Breaking an escort stuns the leader and builds charge.
- **Z** spends 60 Crown Charge on three turns of Star Form once per fight. It boosts direct damage and fills your sparks. Saving to 100 still gives you Crown Burst.
- **H** during a wave launches one charge if you rode into battle. Watch for the **J** counter prompt, shelter behind crates and dodge the falling stones when bosses enrage.
- In the bag, **S** sorts by attack including forge bonuses. **A** switches crafted armor. Finish a three-piece set for regeneration, charge or an extra spark.

## The Daybreak Isles

A train has been arriving on the same morning for forty years. Its only passenger has grown up and would like to get off.

**Start at the Broken Gate.** Walk to the red train on the right and press **E**. The return train is free. You can also walk south from Honeywood, Marigold Port or the Saffron Dunes. Existing journeys can visit immediately.

- Talk to Conductor Otta and inspect the clock to the right of the station. Choose a number there to mark a guardian's trail. Each guardian holds a clock tooth. You can resolve their encounters in any order by fighting, listening or making promises. Their records appear in **J**.
- After all six encounters, return to the clock. Select an answer and confirm with **Enter**. The decision lasts for this journey, changes the passengers on the train, and grants a battle bonus. Return to the six townspeople after finishing their quests to hear how life has changed. The Crown story remains open.
- Press **Y** to open the field guide. Use the arrows or click a card, then press **Enter** to follow a trail. On the lower paths, press **E** near a flying bird to sketch it. Three species grant 6 starting shield, six give a skill point, nine grant an extra starting spark and all twelve unlock Dawn Chorus.
- The first bird you sketch follows you. Use **Space** on a sketched bird in the guide to call it or send it home. Catch its floating feather during a dodge wave to gain the benefit shown on the card. Different birds can restore HP or Focus, slow time, clear missiles, boost shield or add Crown Charge.
- The island bulletin shows four daily field events. Select a location, walk to its pennant and press **E**. Catch runaway letters or falling stars, run a signal relay or escort a flame. Each victory gives gold, a supply and a ticket. Spend a ticket with **E** at any of the four Ribbon Carnival stalls. Leaving a room ends the attempt. Retry for free until dawn.

| Find | Reward | How to use it |
| --- | --- | --- |
| Otta at Daybreak Station | Kitewire | Match A and D as the rings close to expose a weakness. |
| Toma at Tinker Rookery | Pipkin | Ride the beetle into battle to block the first arena hit. |
| Indi at Cinnabar Kilns | Sunspoke | Press Space when the ray crosses each target to clear wisps and chill the enemy. |
| Vio at Mosaic Strand | Extra health and elixirs | Gain 14 maximum HP and two full restores. |
| Paz at Ribbon Carnival | Pendulum | Press Space at the center in both directions to slow the next wave. |
| June at Meridian Square | Skill points and gold | Spend two points in the ability tree with K. |
| Sketch all twelve birds | Dawn Chorus | Play the five notes with A, S and D to restore up to 12 HP. |

## The Last Ferry

Your mother's boat drifts home without her. A brass ticket with two holes in it lets you hear what the guardians are saying. Follow the sound of the bell inland to find Mara. For the opening scene, begin a new journey. Existing characters can read the story in **J** and pick up the investigation in **N**.

- **E** starts a conversation with a quest giver, guide, companion or guardian friend. Use **R** for a private word with Vance or Captain Fenn. This leaves Vance's shop and Fenn's voyages on **E**.
- Click a reply or press **1**, **2** or **3**. **Ask freely** uncovers a story without making a commitment. **Hearth** and **Oath** answers make a promise that lasts for this journey. Close with **Esc** or walk away in the field. Quests still start and pay out when you approach the giver and press **E**.
- **T** opens a conversation during a campaign guardian's turn menu. You can also choose **Talk** under **9 Act**. It costs no turn. A Hearth answer reveals the helpful response in **6 Listen** and lets you miss one extra note. An Oath answer adds 25 Burst charge. Opening the same conversation again never stacks the reward.
- **N** opens the ferry notebook. Follow its leads to compare what the witnesses say with the inscriptions. **Tab** opens your saved conversations and letters. Use the arrow keys to browse. **G** opens the endings gallery with hints, remembered epilogues and letters. **I** shows 24 pairs of townspeople and guardians. Give a promise to the person, talk to the guardian and give your answer there. The new **Offer peace** line depends on the promise you made in town. Confirm it to end the fight as friends.
- Recruits at **Fellowship Dell** remember conversations elsewhere. Talk or give a gift with **E** and invite or rest with **R**. Reach bond three to hear something personal.

Three Hearth replies grant 10 shield at the start of battle. Three Oath replies grant 25 starting Burst charge. You can earn both. Training, Echo Trials and event opponents do not grant story choices.

## A Song for Cirrus

Press **F** to visit Ember Camp. Speak to **Aeronaut Nia** on the north path with **E**. Her quest appears in **L** under *A Song for Cirrus*.

Listen for three chimes in the Gilded Finch, Minnow Pier and Prism Quarry. You can ring them in any order, even before meeting Nia. When all three have sounded, a new road appears south of Fellowship Dell. Cross into Cloudsea and use the singing conch. Walk between the bells and press **E** to repeat the sequence of symbols above the pier. There is no time limit on the first song and sound is optional.

Return to Nia for 60 gold and **Cirrus**, a skywhale who moves 42% faster than walking. While riding him, press **Space** once, then again as the first dash finishes. You can change direction between dashes. Both dashes recharge together. **H** mounts or dismounts and **B** cycles mounts.

After the first song, the conch offers a new sequence each in-game dawn. Perform it for 45 gold and full Focus once per day.

## Walk the western roads

From the Broken Gate head west through Clover Downs, Windcup Downs and on to Rowan Cottage. There are two more ways in. Walk west from Roseapple Wood to the Gilded Finch, or head west from the Drowned Bells to Minnow Pier. You can also press **F** on the road to visit Ember Camp. Press **F** again while still in camp to return to your previous spot. Taking a trail or fast traveling out of camp ends that return trip.

Move with **WASD** or the **arrows**. Approach a character or object and press **E**. **O** opens the Realm book. Choose a destination to mark a route, then follow the gold diamond to the exact spot. Selecting the same entry again clears the route. Use **Tab** on the road to travel back to a discovered safe place.

| Place | Try this |
|---|---|
| Rowan Cottage | Walk to the paint tins, porch, front steps, barley, coop and dragon nest. Crops mature at dawn. Feed the rescued egg a fish on three different days. |
| Ember Camp | Rest in the tent, advance time at the clock, tell a story at the fire, cook at the pot, craft at the anvil or visit the training master. Select a recipe by number or click. Walk away or press **Esc** to close the panel. |
| Windcup Downs | Race from the striped arch with a mount. For the six-second practice sprint, press **E** at the southwest flag, the east flag and then the north flag. |
| Gilded Finch | Play cards at the green table, ask the fiddler for a song, buy stew or listen to stories. |
| Minnow Pier | Use the red rod for the derby, the white rod for ordinary fishing and the sign to check your records. **R** also enters the derby at any of the six original floats. |
| Fellowship Dell | Meet unlocked companions at their posts. **E** talks or gives a gift. **R** invites a companion or lets them rest. Two can travel with you. |
| Aster Keep | Supply the scaffold with 50 gold and two iron per stage. After three stages, press **E** twice at one charter to sign permanently. Meet the bounty hunter at his stall. |
| Lion Arena | Fight three tournament bouts at the gate, hit the practice dummy or start an Echo Trial at the glowing crystal. **R** at the crystal resets your streak. |
| Prism Quarry | Gather daily iron at the blue crystals, send the cart along the track and descend through the timber arch. |
| Mask Alley | Borrow a disguise at the tailor’s stall. Practice opening the lock by pressing **E** when the pointer hits gold, then enter the heist through the vault door. |
| Somnus Grove | Gather three stars for Focus and gold. Use the clock to reach dusk and walk up to the dream gate. |
| Veil Belfry | Call a fallen spirit, examine the relic altar, or ring the bell at night after two voyages. |

## Try the new combat first

Press **T** on the title screen. The Sparring Hall gives you all 15 weapons and 30 guardians without using a campaign save. Press **C** to cycle through the four lineages. Left and Right change opponents, Up and Down change weapons, and **P** switches between normal and enraged patterns. **Enter** starts a duel. **Space** jumps directly into a dodge wave. **Esc** from the main battle menu returns to the hall.

For a first duel, try the rusty blade against the Tide Mother. Press **1**, tap **Space** at both green marks, then watch for the parry meter. When the tide starts pulling you down, move out of the gold circles before the tentacles strike.

### Attack and defend

- **1** starts your equipped weapon's technique. Timing improves damage up to 2.12× and grants extra charge. **Esc** during a technique gives a quick, weaker hit.
- Swords and Moonreap use timed beats. With the Guardian Axe, block with **F** and answer with **Space**. Use the arrow keys for Nightfang's sequence and the Ember Staff's rune. Steer the spear or bow with Left/Right or the mouse. Tap **Space** to thrust. Hold it and release in the green zone for the bow, maul and Crown Blade.
- **2** opens skills, **3** defends, **4** uses supplies and **5** activates Crownburst with a full meter. Armor breaks after several direct hits, briefly staggering the opponent and increasing damage. Bosses call wisps that fire extra shots. Reflections, sweeping skills, Moonreap and area spells can clear them.
- Watch for the short **F** parry before the enemy wave. A successful parry reduces any damage that gets through and adds Crown Charge. A stunned or evaded opponent skips the wave.
- During the wave use **WASD** or **arrows** to move the hero. **Space** dashes through hazards. **F** reflects projectiles and counters sword lines. **J** cuts shots or webs. **K** jumps rings, ground blasts and lava. **Esc** pauses the wave. Gold outlines warn of danger. Gold stars grant charge.
- The number of hits determines damage at the end of the wave. Taking zero hits earns 15 charge. A last-second dash slows time. Enraged bosses attack faster and resummon wisps.

### Signature arts

Precision strikes, parries, cuts, reflections, perfect dodges, stars and flawless waves build a chain and fill three sparks. Getting hit breaks the chain. You keep the sparks. Press **R** or click the lit meter during an enemy wave to spend three sparks on one art per wave. At a chain of six or more the Crown adds an echo strike and restores 8 Focus.

| Lineage | Art | Effect |
| --- | --- | --- |
| Royal Vanguard | Bastion | Gain 16 shield and clear nearby shots and traps. |
| Ember Arcanist | Firefall | Burn the guardian, deal damage and scatter the wisps. |
| Shadowblade | Nightstep | Vanish for 1.4 seconds and make your next weapon strike critical. |
| Dawn Chronist | Rewind | Erase the current wave's hits, heal and cleanse ailments. |

The right panel previews HP and shield after the current wave's direct damage. Poison, burn and regeneration resolve separately. The Chronist has a longer parry window and slows hazards. Visit the master at Ember Camp to specialize in Focus recovery, an extra spark or stronger healing.

### Other ways to win

**6** listens to a guardian. **9** opens context-sensitive actions in campaign fights. Feed or tame the wolf, listen to a spirit, or offer a potion to a wounded guardian. A truce lets you withdraw, but a returning rival has stronger strikes. A purchase from Vance helps with the bandit.

**7** casts runes. Combine two elements on separate turns in either order. An enemy special that hits can react with your first rune before you complete the pair.

| Pair | Effect |
|---|---|
| Water + Lightning | Three chained strikes |
| Fire + Wind | Fire tornado and four turns of burn |
| Ice + Heavy | Shatter armor and stun |
| Poison + Fire | Toxic explosion |
| Water + Ice | Freeze and skip a wave |
| Dark + Light | Eclipse restores half the damage as HP |

**8** calls a party member. Each ally can help once per encounter. Two allies with bond level 2 can use Twin Oath, combining their powers with a bonus hit and stun.

## The Realm book

Press **O** while exploring. Change tabs with **Left/Right** or **Tab**. Select a row by number or click. Party and Relics manage your equipment and team. The other pages show routes and local news.

| Page | Things to try |
|---|---|
| Party | Invite two of Wick, Ivy, Brokk, Sera, Rime, Mae, Briar and Ember. Each row lists the requirement. |
| Bonds | Talk once a day or offer materials to deepen a friendship. |
| Relics | Equip one of seven randomized relics. A second click removes it. Bloodletter spends HP on skills and runes. The Cursed Crown doubles direct damage but strengthens enemy attacks. |
| Homestead | Paint and furnish your cottage, grow barley, raise a hen and feed the egg from the Ashen Throne on three separate days. |
| Keep | Rebuild three stages and choose a permanent health or attack bonus. Wear a disguise, face a bounty hunter, revisit fallen spirits or seek a hidden bell at night after two voyages. |
| Adventures | Race a mount, mine crystals, play guardian cards, enter a fishing derby or arena tournament, evade sentries and explore dream mazes. |
| Road news | Find Courier Tavi, interact with a daily event, dig up marked treasure or visit the dancers at a Bellwick festival. |
| More trails | Track Echo Trials, cooking, crafting, mastery, stories, catch records, sprint flags and lock practice. |

Three friendships grant protection in battle. If fallen guardians outnumber friends by three, a bounty hunter pursues you in several settlements and fields. A disguise hides you. A boss victory brings a festival until dawn. Rebuilding the keep makes it permanent.

In the Windcup, switch lanes with **Up/Down** and use **Space** to sprint. In the mines, walk into rock to spend a dig. Clear three floors for the Moonreap scythe. Use **Space** to wait in the heist. In the card game, match or beat the shown stat to win a trick. For the fishing derby, begin at a fishing location and land three fish totaling at least 2.4 kg.

## The Southern Roads

From the Broken Gate, go **west** to Clover Downs for your first mount. Talk to Pip, head south for a Roseapple and return. Go **east** to Bellwick to follow the lanterns to the coast, or **south** to cross Kingfisher Ford. The courtyard to the **north** leads into the original royal vault.

- **Explore**. Walk through a marked exit to change scenes. Follow the gold diamond for the crown or a tracked tale. Hover over a place to see which keys or encounters open its red roads. Random door knockbacks have been removed.
- **Travel**. Open the map with **Tab** and click a safe destination, or use the arrow keys and **Enter**. Places with guardians become safe when you befriend or defeat them. The secret treasury stays hidden until you resolve the crypt.
- **Meet the locals**. Press **E** and walk away to close a conversation. Exclamation marks indicate quests and question marks indicate rewards. Items you find before talking to the quest giver count.
- **Ride**. Pip's bay cob Bramble is the fastest. Keeper Reed's moon stag Lumen adds 12 starting shield. Ranger Tor's wolf Rime adds 25 starting Crown Charge. Mount bonuses apply when you ride into an encounter.
- **Listen**. Choose **6** from the main battle menu. Read the clue and pick a response with **1** or **2**. Move between lanes with **A/D**, arrow keys or mouse clicks to catch notes on the gold line. Catch four of six notes, or six of eight against a boss. A failed attempt gives the guardian a turn. A successful accord earns the same XP, gold and passage as a fight. Come back to talk to your new friend.
- **Decide when to finish**. After meeting the Crown Keeper, you can keep exploring. Press **E** at the Shattered Crown to preview your options. **Enter** confirms the selected answer. **Esc** lets you reconsider or return to the road.

## The Bellflower Coast

Go **south twice** from the Broken Gate, crossing the bridge at Kingfisher Ford. The shore runs west to east through the Drowned Bells, Honeywood, Marigold Port, Shipbreak Strand, Saffron Dunes and Cathedral Reef. Five roads lead north, so you can come back through Roseapple Wood, the ford, Lantern Fen, Heather Rise or Stormwatch.

- Meet **Lark, Fenn, Sal and Mae**. Their four tales can be completed in any order. Each guardian can be fought or befriended. The last turn-in restores the Bellflower and awards 120 gold.
- Return to **Captain Fenn** in Marigold Port and press **E**. Pick a route with **1–3**. Steer with the arrow keys or **WASD**. Press **Space** for a gust of speed. Collect the gold markers in any order and return to the green harbor. Whirlpool hits add three seconds to your time. **Esc** abandons the crossing.
- Each first crossing earns gold, a skill point and a story. Finish all three for 15 extra maximum HP. Race your best times on repeat trips.
- Visit the **Drowned Bells** after sailing. Each crossing brings a different villager home. Greet all three for **Skiff**, a giant tide pelican with a longer dash and 20 extra Focus on entering combat.

## Life on the road

A day takes four minutes in the active overworld. Menus, fights, fishing and sailing pause the clock. Rain increases harvests and fish weight. Press **E** near a sparkling patch for mint, berries, barley or iron. Supplies regrow at dawn.

Press **F** to visit Ember Camp and walk up to the station you need. Time passes while you browse recipes.

- **Rest** at the tent to restore health and Focus at dawn. The clock advances one phase. The campfire has six stories that unlock as you travel.
- **Kitchen** prepares one meal for three battles. Choose extra shield, regeneration, Crown Charge or direct damage.
- **Workshop** makes battle supplies and five permanent upgrades. The braided line widens your fishing net. The pack improves harvests. Boots shorten dash cooldown. The whetstone and lining boost attack and health.
- **Mastery** offers three specializations per lineage at levels 1, 3 and 5. Change freely between unlocked choices.
- **Catch book** at Minnow Pier records your heaviest catch of each species. Press **E** by a red float and **Space** to begin. Hold **Space**, **E** or the left mouse button to move the net right. Release to drift left. Follow the fish for a catch. Each of the six spots has one fish at dawn and day, another at dusk and night.
- **Echo Trials** at Lion Arena replay guardians you have resolved. Fight or listen. Each fifth round is a boss. Beating your best round earns bonus XP and gold. A new fifth-round milestone also earns a skill point. **Esc** at the main action menu ends the streak. Losing returns you to the arena with 1 HP. Your record and world choices survive, and used supplies stay spent.

## The Star Bridge

Talk to **Stargazer Sera** at the Broken Gate to begin *A Tail of Two Stars*. The first mirror stands across the carpet from Sera. The second is at Kingfisher Ford. For the third, resolve the Book Slime encounter and go north through the Astral Observatory to **Starfall Terrace**.

Press **E** near a mirror. Guide a single beam through every star and into the gold ring. Click a mirror or press its number to rotate it. Arrow keys select a mirror and **Space** turns it. **H** suggests a move, **R** resets that board, and **Esc** saves and leaves. You can solve the three boards in any order.

Once all three mirrors shine, go west from the terrace to **Skyroot Haven**. Meet **Wick** beneath the tree and return to Sera for a skill point. Wick follows alongside your mount. Once per battle, he can rescue you from a fatal blow, clear burn and poison, and restore a quarter of your maximum health.

Check **Tab** for Wick's trails. Approach each golden spark and press **E** to recover a comet shard. Collect all three to restore your Focus and permanently raise its maximum by 15.

## Running from the complete source

The downloads above contain the latest game. This release updates the two game downloads and player guide only. The Python files on GitHub are from an earlier version. Building and testing this version requires the complete development folder, including `build_windows.py` and `test_journey.py`.

If you have that folder, install Pygame if needed. Tested with Python 3.11 and Pygame 2.6.1.

```powershell
pip install pygame
```

Start the game from this folder.

```powershell
python main.py
```

On 64-bit Windows you can build your own single-file release. Run these commands from the source folder. This build was tested with Python 3.11.9, Pygame 2.6.1 and PyInstaller 6.22.3.

~~~powershell
python -m pip install pygame==2.6.1 pyinstaller==6.22.3
python -B build_windows.py
Start-Process -FilePath .\build\release\Crownbearer.exe -ArgumentList '--self-test' -WindowStyle Hidden -Wait -PassThru | Select-Object ExitCode
~~~

Use the executable in `build\release`. The build packages only the four named tracks from the music folder and checks the final archive for player files. The optional self-test runs with an isolated profile, dummy audio and a headless display. Exit code 0 means it reached the title, loaded music, verified three empty slots and a zero Storm Run record, saved and restored a guild visit and a Far Reach decision, restored a hunt on the Wild Roads, entered a real-time ambush and a squad battle, started both Storm Run and a Trial Forge challenge, practiced with Vance and Fenn, resumed a derby, landed a fish, marked a reachable guardian, opened practice after defeat and checked the quit menu.

## Controls

- **F4** changes language. **F5** opens the guide in the field. Use **Up / Down** to choose a section and **Left / Right** for another page.
- **F6** opens Lanternwater. **F7** opens the Legacy Atelier. **F8** opens photo mode in the kingdom. Finish the guided steps or skip them with **F5**, then **Space**, to use all field commands.

- On the title screen, **1–3** choose a save slot. **Enter** continues or begins a journey. **N** starts a fresh one. At lineage selection **1–4** choose a class and **Left/Right** change difficulty.
- In the field **F** visits Ember Camp. In combat **F** or a click on the meter while the pointer is green parries the attack for roughly one third damage and 15 Crown Charge.

- **L** opens Roadside Tales. Use Up/Down and Enter or click a quest to track it. Select it again to clear the route.
- **H** calls or dismisses your mount. **B** changes companions.
- **WASD** or **Arrow Keys**: Move
- **SPACE** or **Left Shift**: Dash (with cooldown, afterimage trail, and crate smashing)
- **E**: Collect items, open chests, smash crates, talk to NPCs, read lore tablets, and use shrines/fountains
- **Q**: Use a Health Potion outside of battle
- **G**: Cycle through your owned accessories
- **K** opens the Ability Tree. Select a skill to inspect it, then press **Enter** to invest. **1-8** spend a point directly.
- **I**: Open Inventory & Arsenal (click or press **1-9 / 0** to switch weapons, **Tab** for the next page, click or **G** for accessories, **U** for Potion, **T** for Tonic)
- **C** opens the Hero Record in the kingdom.
- **J** opens the Royal Chronicle. Use **Up/Down** or **Page Up/Page Down** to revisit chapters, inscriptions and stories. **Left/Right** or the mouse wheel turns pages within a long entry. **Tab** shows achievements.
- **V**: Open Monster Bestiary
- **TAB** opens or closes the world map and pauses movement.
- **M**: Mute / Unmute sound effects and music
- **1-4** (or **Mouse Click**): Choose battle actions (Attack, Skills, Defend, Items)
- **5** or **SPACE** (in battle at 100% Crown Charge): Unleash **CROWNBURST** ultimate
- **1-8** (or **Mouse Click**): Choose learned skills in battle
- **1-6** (or **Mouse Click**): Choose battle items
- **1-9 / 0** (or **Mouse Click**): Buy items in the shop
- **ENTER** or **SPACE**: Continue story panels / embark
- **Esc** closes a menu or pauses the game. While paused, **S** saves, **T** saves and returns to the title, and **B** toggles music.
- **Leaving the game**. Open the menu with **Esc** on the title, defeat or victory screen and select **Quit game**. In the kingdom or while exploring the Wild Roads, select **Save & quit** from the Esc menu. Click a choice or use the arrows and Enter. Esc again goes back. Quitting after defeat preserves the last save.
- **Enter** retries the last save after a loss. **R** starts a new journey after winning or losing.

## Features

- **Four lineages and three difficulty modes** let you choose the **Royal Vanguard**, **Ember Arcanist**, **Shadowblade** or **Dawn Chronist**. Each class has unique stats, a starting skill, cloak/armor colors, and a combat passive. Play on **Adventurer** (0.95 HP / 0.90 ATK), **Heroic** (1.30 HP / 1.25 ATK, +25% rewards), or **Nightmare** (1.75 HP / 1.60 ATK, +60% rewards). Enemies also scale with your level.
- **The original 18 rooms**. The main path runs from The Broken Gate to The Crown Sanctum. Side rooms include The Astral Observatory, The Dwarven Forge, The Blighted Hollow, Moonlit Conservatory, The Smugglers' Camp, The Forgotten Barrows, The Glacier Caverns, The Molten Depths, and the secret **Sunken Treasury** (`vault`). Every room has themed floors, obstacles, dynamic torches, and glowing portal doors.
- **30 guardians** include the Paper Kitsune, Honeyback, Glasshorn, Lantern Kelpie, Signal Mantis and Hour Heron. The trails and coast add the Fen Skitter, Rime Skitter, Storm Roc, Brass Sentinel, Hull Hermit, Sun Moth and Tide Mother. Each foe has its own sprite, attack pattern, skill, and intent telegraph. Stronger foes inflict debuffs such as Burn, Poison, Weaken, and Chill. Enemies include the Cinder Rat, Book Slime, Starlight Golem, Royal Guard, Slag Gargoyle, Fang Wolf, Spore Stalker, Oathbound Shade, Moonlight Weaver, Bone Knight, Bandit Brute, Barrow Wight, and Frost Revenant. Bosses include the Storm Roc, Tide Mother, Vault Mimic, Ash Wyrm, Magma Serpent and Crown Keeper. They enrage in their second phase.
- **Animated Battle Arena & Crownburst**: Hero and monster sprites face off with attack lunges, particle bursts, hit flashes, screen shake, and enemy intent telegraphs. Battle effects include Burn, Stun, Vulnerable, Chill, Poison, Weaken, Regen, Shield, and Guard. The **Crownburst** ultimate unlocks at 100% Crown Charge.
- **8 Learnable Skills**: Spend Skill Points in the Ability Tree. Skills have prerequisites and 3 upgrade levels each:
  - **Power Strike** (15 MP): Heavy strike with a 40% Stun chance.
  - **Healing Light** (18 MP): Heal, cleanse debuffs, and gain Regen.
  - **Whirlwind** (22 MP, needs Power Strike): Heavy damage and Vulnerable.
  - **Ember Bolt** (20 MP, needs Power Strike): Magic damage and Burn x3.
  - **Guardian Oath** (20 MP, needs Healing Light): Heal, gain Shield, and halve incoming damage.
  - **Shadow Step** (28 MP, needs Whirlwind): Guaranteed Crit and automatic Evade.
  - **Solar Flash** (30 MP, needs Ember Bolt): Radiant damage, Burn x3, heal 20% HP, and +10 Shield.
  - **Frost Nova** (26 MP, needs Guardian Oath): Frost damage, 60% Stun chance, and Chill.
- **15 weapons and eight accessories** include weapons such as the Hunter's Bow, Ember Staff, Frostbite Spear, Guardian Axe, Forgebreaker Maul, Crown Blade, Glacier Edge, and Nightfang Dagger. Each weapon has a unique combat perk. Accessories such as the Iron Signet, Starlight Lens, Moonblossom Ring, Dragonheart Talisman, Cutthroat Bandana, Barrow Amulet, and Glacier Pendant add stats, starting shields, or regeneration. Equip accessories from the Inventory screen or with **G**.
- **8 battle items** include Health Potion, Focus Tonic, Firebomb, Frost Flask, Iron Ward Scroll, Elixir of Dawn, Rift Scroll and Spring Scroll. Use potions and tonics in the field and all eight items from the battle Items menu.
- **Gold Economy & Merchant Vance**: Smash crates and urns, open guarded treasure chests, and defeat monsters to earn Gold. Merchant Vance at The Broken Gate sells 10 items: potions, tonics, battle items, and permanent upgrades (+2 ATK, +15 Max HP, +20 Max Focus, +5% Crit).
- **23 side quests** take you across the railway islands and the old kingdom. Help Pip, Mayor Ada, Keeper Reed, Miller Nell, Ranger Tor, Scout Ivy, Stargazer Sera, Aeronaut Nia and the Bellflower crew. Light coastal signals, recover winter mail and wake the antler stones.
- **Bestiary, achievements and autosave** let you track progress across 27 achievements with live toast popups. Browse the illustrated Bestiary (**V**), reread lore and stories (**J**), explore via the live Minimap / **TAB** World Map, and resume anytime via `savegame.json`.
- **Procedural Audio Engine**: Synthesized sound effects and 4 adaptive background synth tracks (`title`, `explore`, `battle`, `boss`) with vibrato, detuned pads, bells, choir, harmony, ping-pong echo, and click-free loop fades. The game needs no external audio files.


## Endings and saves

**Permadeath is optional and off by default.** Press **P** during lineage selection to enable it for a new journey. A fatal campaign defeat seals that slot, including defeats in Realm challenges. Practice and Echo Trials are exempt. Sealed saves remain on disk and cannot be continued. A new journey can replace a sealed slot when all slots are full.

The same final answer can have different consequences depending on who remembers your promises. Visit at least 29 places and complete 12 side quests for S rank. After winning, press **C** to keep exploring. Look for the lanterns and speak to Mara at the Broken Gate. Check **N**, then **Tab** for a letter. Return to the Crown to give another answer without undoing earlier promises.

<details>
<summary>How to reach the five endings</summary>

| Final choice | Requirement | Ending |
| --- | --- | --- |
| Take the watch | Fewer than three Oaths | The Iron Crown |
| Take the watch | Three or more Oaths | The Dawn Watch |
| Cut the rope | Fewer than three Hearth promises | Low Water |
| Cut the rope | Three or more Hearth promises | A Hundred Windows |
| Sing the lost verse | All three clues, at least one reply of each kind and at least one guardian friend | The Last Ferry |

For the clues, ask Lyra, Brokk and Elara about the past. Other witnesses can give the same evidence. You can also inspect the Archivist's Journal in the library, the King's Epitaph in the crypt and the Conservatory Plaque in the garden. The fifth ending still needs a living guardian on your side.

</details>

**P** on the victory screen starts **New Game +** in a free slot. Keep your lineage, difficulty, stats, experience, skills, mastery, equipment, permanent tools and your list of discovered endings. Guardians grow stronger each cycle. The map, quests, supplies, mounts and relationships start fresh.

When running from Python, slot 1 uses the original `savegame.json` next to `main.py`. Slots 2 and 3 use `savegame-2.json` and `savegame-3.json`. Older saves gain the new areas and activities automatically. Starting a fresh journey uses an empty slot when available. With all three full, the game asks before replacing the selected adventure. New Game + always needs an empty slot.

With the complete source, run `python -B test_journey.py` for headless checks of routes, collision reachability, quests, attack patterns, weapons, spells, relics, practice isolation, side activities, mirror puzzles, companions, fishing, camp upgrades, sailing, save migration, permadeath, New Game +, dialogue, peace offers, the ferry notebook, both island epilogues, bird abilities, daily events and all five Crown endings. The checks also cover Cairn travel, the three valley endings, the sisters, the gauntlet, the Abyss, the silver hunt, hidden seals, equipment, keyboard remapping, simulated controller input and backup recovery. First Steps tests cover six lessons, returning to a paused derby, new accounts and fishing movement across frame rates. The Wild Roads checks cover all 64 areas, all 30 real-time guardian outcomes, hunts, weather crossings, climbing, weapon paths, dungeon saves, the Trial Forge, Last Howl and the six arena hazards. The tests also cover suggested levels, route finding, repeated Esc presses after defeat, window close events and failed saves during exit. Windows profile tests check that prior saves and records stay separate, that all three slots start empty and that new journeys resume. Skill tests cover all 16 rank-three gifts, both orders of each skill pair, saved choices, refunds and the tree layout. Tests use temporary saves and dummy SDL drivers.

The Tempest checks cover all 178 directed kingdom crossings, Far Reach landmarks, all four council outcomes, activity rewards, a rift defeat and reload, all eight breakable guardians, simulated dodging and Storm Run save isolation.
