# The Lost Vault: Crownbearer

A 1280x720 2D story RPG made with Pygame. It has 3 playable classes, 3 difficulty modes, 18 rooms, 17 enemies and bosses, 9 weapons, 8 accessories, 8 skills, NPC side quests, a merchant shop, a secret treasury, a bestiary, 16 achievements, procedural pixel-style artwork, and synthesized audio and music.

## Run

Install Pygame if needed:

```powershell
pip install pygame
```

Start the game:

```powershell
python main.py
```

## Controls

- **WASD** or **Arrow Keys**: Move
- **SPACE** or **Left Shift**: Dash (with cooldown, afterimage trail, and crate smashing)
- **E**: Collect items, open chests, smash crates, talk to NPCs, read lore tablets, and use shrines/fountains
- **Q**: Use a Health Potion outside of battle
- **G**: Cycle through your owned accessories
- **K**: Open the Ability Tree (click nodes or press **1-8** to learn/upgrade)
- **I**: Open Inventory & Arsenal (click or press **1-9** to switch weapons, click or **G** for accessories, **U** for Potion, **T** for Tonic)
- **C**: Open Character Status & Run Statistics
- **J**: Open Royal Chronicle & Achievements (**TAB** to switch tabs)
- **V**: Open Monster Bestiary
- **TAB**: Toggle full World Map overlay
- **M**: Mute / Unmute sound effects and music
- **1-4** (or **Mouse Click**): Choose battle actions (Attack, Skills, Defend, Items)
- **5** or **SPACE** (in battle at 100% Crown Charge): Unleash **CROWNBURST** ultimate
- **1-8** (or **Mouse Click**): Choose learned skills in battle
- **1-6** (or **Mouse Click**): Choose battle items
- **1-9 / 0** (or **Mouse Click**): Buy items in the shop
- **ENTER** or **SPACE**: Continue story panels / embark
- **ESC**: Pause menu (Save, Bestiary, Chronicle, Music toggle, Title, Quit) or close modals
- **R**: Start a new journey after winning or losing

## Features

- **3 Playable Lineages & 3 Difficulty Modes**: Choose between **Royal Vanguard**, **Ember Arcanist**, or **Shadowblade**. Each class has unique stats, a starting skill, cloak/armor colors, and a combat passive. Play on **Adventurer** (0.95 HP / 0.90 ATK, 12% door detection), **Heroic** (1.30 HP / 1.25 ATK, +25% rewards, 18% door detection), or **Nightmare** (1.75 HP / 1.60 ATK, +60% rewards, 26% door detection). Enemies also scale with your level.
- **18 Hand-Crafted Procedural Rooms**: The main path runs from The Broken Gate to The Crown Sanctum. Side rooms include The Astral Observatory, The Dwarven Forge, The Blighted Hollow, Moonlit Conservatory, The Smugglers' Camp, The Forgotten Barrows, The Glacier Caverns, The Molten Depths, and the secret **Sunken Treasury** (`vault`). Every room has themed floors, obstacles, dynamic torches, and glowing portal doors.
- **17 Enemies, Mini-Bosses & Bosses**: Each foe has its own sprite, attack pattern, skill, and intent telegraph. Stronger foes inflict debuffs such as Burn, Poison, Weaken, and Chill. Enemies include the Cinder Rat, Book Slime, Starlight Golem, Royal Guard, Slag Gargoyle, Fang Wolf, Spore Stalker, Oathbound Shade, Moonlight Weaver, Bone Knight, Bandit Brute, Barrow Wight, and Frost Revenant. Bosses are the Vault Mimic, Ash Wyrm, Magma Serpent, and Crown Keeper, with a 2-phase boss enrage.
- **Door Detection Trap**: After you enter a room, the door may detect you. The chance is 12% on Adventurer, 18% on Heroic, and 26% on Nightmare, plus 7% if the room still has a living guardian. You get a 1-second grace period to step away from the door first. The entrance is safe. On detection, a message and toast show, and the door's ward hurls you back into the previous room near its door. Each arrival rolls only once, so detection cannot loop.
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
- **9 Weapons & 8 Accessories**: Collect weapons such as the Hunter's Bow, Ember Staff, Frostbite Spear, Guardian Axe, Forgebreaker Maul, Crown Blade, Glacier Edge, and Nightfang Dagger. Each weapon has a unique combat perk. Accessories such as the Iron Signet, Starlight Lens, Moonblossom Ring, Dragonheart Talisman, Cutthroat Bandana, Barrow Amulet, and Glacier Pendant add stats, starting shields, or regeneration. Equip accessories from the Inventory screen or with **G**.
- **6 Battle & Field Consumables**: Health Potion, Focus Tonic, Firebomb, Frost Flask, Iron Ward Scroll, and Elixir of Dawn. Use potions and tonics in the field, and all six items in battle from the ITEMS menu.
- **Gold Economy & Merchant Vance**: Smash crates and urns, open guarded treasure chests, and defeat monsters to earn Gold. Merchant Vance at The Broken Gate sells 10 items: potions, tonics, battle items, and permanent upgrades (+2 ATK, +15 Max HP, +20 Max Focus, +5% Crit).
- **NPCs & 5 Side Quests**: Talk to Archivist Lyra, Master Smith Brokk, Sister Elara, Smuggler Mira, and Seer Orin. Each gives a side quest. Complete them for Gold, XP, Skill Points, rare items, and weapons.
- **Monster Bestiary, Achievements & Auto-Save**: Unlock 16 achievements with live toast popups. Browse the illustrated Bestiary (**V**), track 19 lore and story chapters (**J**), explore via the live Minimap / **TAB** World Map, and resume anytime via `savegame.json`.
- **Procedural Audio Engine**: Synthesized sound effects and 4 adaptive background synth tracks (`title`, `explore`, `battle`, `boss`) with vibrato, detuned pads, bells, choir, harmony, ping-pong echo, and click-free loop fades. The game needs no external audio files.
