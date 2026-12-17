import pygame

WIDTH = 1280
HEIGHT = 720
WORLD_WIDTH = 960
WORLD_HEIGHT = 640
PLAY_TOP = 101
PLAY_BOTTOM = 625
PLAYER_SPEED = 320
SCALE_X = WIDTH / WORLD_WIDTH
SCALE_Y = HEIGHT / WORLD_HEIGHT


def scale_rect(rect):
    return pygame.Rect(
        round(rect.x * SCALE_X),
        round(rect.y * SCALE_Y),
        round(rect.width * SCALE_X),
        round(rect.height * SCALE_Y),
    )


def scale_point(point):
    return (round(point[0] * SCALE_X), round(point[1] * SCALE_Y))


CLASSES = {
    "vanguard": {
        "id": "vanguard",
        "name": "Royal Vanguard",
        "title": "Shield of Asteria",
        "color": (95, 165, 240),
        "cape": (145, 36, 52),
        "health": 66,
        "focus": 45,
        "attack": 7,
        "potions": 3,
        "gold": 25,
        "starting_skill": "power_strike",
        "passive": "Bulwark: Start every battle with +8 Shield.",
        "description": "Armored frontline heir with high health, bonus attack, and starting Power Strike.",
    },
    "arcanist": {
        "id": "arcanist",
        "name": "Ember Arcanist",
        "title": "Keeper of Flame",
        "color": (245, 145, 70),
        "cape": (82, 52, 138),
        "health": 52,
        "focus": 70,
        "attack": 5,
        "potions": 2,
        "gold": 30,
        "starting_skill": "healing_light",
        "passive": "Channel: +4 extra Focus regen per round & +20% Skill Power.",
        "description": "Master of ancestral magic with deep Focus reserves and Healing Light unlocked.",
    },
    "shadowblade": {
        "id": "shadowblade",
        "name": "Shadowblade",
        "title": "Phantom Heir",
        "color": (185, 125, 245),
        "cape": (36, 42, 62),
        "health": 54,
        "focus": 55,
        "attack": 6,
        "potions": 2,
        "gold": 35,
        "starting_skill": "power_strike",
        "passive": "Ambush: First strike in every battle is a guaranteed Crit (+10% base Crit).",
        "description": "Swift duelist with faster Dash cooldown, extra Gold, and lethal critical strikes.",
    },
}


DIFFICULTIES = {
    "adventurer": {
        "id": "adventurer",
        "name": "Adventurer",
        "hp_mult": 0.95,
        "atk_mult": 0.90,
        "reward_mult": 1.0,
        "door_detect": 0.12,
        "desc": "A fair challenge with lighter enemy pressure.",
    },
    "heroic": {
        "id": "heroic",
        "name": "Heroic",
        "hp_mult": 1.30,
        "atk_mult": 1.25,
        "reward_mult": 1.25,
        "door_detect": 0.18,
        "desc": "True RPG challenge (+25% Gold & XP).",
    },
    "nightmare": {
        "id": "nightmare",
        "name": "Nightmare",
        "hp_mult": 1.75,
        "atk_mult": 1.60,
        "reward_mult": 1.60,
        "door_detect": 0.26,
        "desc": "Deadly guardians and bosses (+60% Gold & XP).",
    },
}


WEAPONS = {
    "rusty_blade": {
        "id": "rusty_blade",
        "name": "Rusty Blade",
        "damage": 0,
        "crit_bonus": 0.05,
        "perk": "Balanced: +5% Crit Chance",
        "perk_type": "none",
        "color": (185, 192, 200),
        "description": "A worn blade that still cuts true in a steady hand.",
    },
    "hunter_bow": {
        "id": "hunter_bow",
        "name": "Hunter's Bow",
        "damage": 4,
        "crit_bonus": 0.20,
        "perk": "Keen Eye: +20% Crit Chance",
        "perk_type": "crit",
        "color": (195, 145, 85),
        "description": "Fast and deadly precise against beasts of the vault.",
    },
    "ember_staff": {
        "id": "ember_staff",
        "name": "Ember Staff",
        "damage": 6,
        "crit_bonus": 0.10,
        "perk": "Kindling: Attacks ignite Burn & +3 Skill Power",
        "perk_type": "burn",
        "color": (255, 140, 60),
        "description": "An ancient staff humming with undying ember magic.",
    },
    "frost_spear": {
        "id": "frost_spear",
        "name": "Frostbite Spear",
        "damage": 7,
        "crit_bonus": 0.12,
        "perk": "Chill: Attacks weaken enemy damage by 20%",
        "perk_type": "chill",
        "color": (125, 220, 255),
        "description": "Forged from glacial silver beneath the Moonlit Conservatory.",
    },
    "guardian_axe": {
        "id": "guardian_axe",
        "name": "Guardian Axe",
        "damage": 8,
        "crit_bonus": 0.10,
        "perk": "Bulwark: Gain +5 Shield on basic attacks",
        "perk_type": "shield",
        "color": (175, 205, 235),
        "description": "A heavy war-axe forged for the royal vanguard.",
    },
    "forge_maul": {
        "id": "forge_maul",
        "name": "Forgebreaker Maul",
        "damage": 11,
        "crit_bonus": 0.08,
        "perk": "Concuss: 25% chance to Stun on basic attacks",
        "perk_type": "stun",
        "color": (255, 175, 95),
        "description": "A dwarven warhammer still glowing from the deep forge.",
    },
    "crown_blade": {
        "id": "crown_blade",
        "name": "Crown Blade",
        "damage": 13,
        "crit_bonus": 0.18,
        "perk": "Sovereign: +18% Crit & Lifesteal 25% of attack damage",
        "perk_type": "lifesteal",
        "color": (255, 215, 95),
        "description": "A legendary radiant sword forged for Asteria's champion.",
    },
    "glacier_edge": {
        "id": "glacier_edge",
        "name": "Glacier Edge",
        "damage": 9,
        "crit_bonus": 0.14,
        "perk": "Rime: Attacks Chill foes (-20% enemy DMG for 2 turns)",
        "perk_type": "chill",
        "color": (150, 230, 255),
        "description": "A crystal blade cut from the heart of the Glacier Caverns.",
    },
    "nightfang": {
        "id": "nightfang",
        "name": "Nightfang Dagger",
        "damage": 10,
        "crit_bonus": 0.28,
        "perk": "Assassin: +28% Crit & 20% chance to Stun",
        "perk_type": "stun",
        "color": (190, 130, 250),
        "description": "A cutthroat's fang that strikes before the victim blinks.",
    },
}


ACCESSORIES = {
    "iron_signet": {
        "id": "iron_signet",
        "name": "Iron Signet",
        "bonus_hp": 15,
        "bonus_focus": 0,
        "bonus_atk": 0,
        "bonus_crit": 0.0,
        "start_shield": 5,
        "regen_hp": 0,
        "regen_mp": 0,
        "color": (180, 195, 215),
        "perk": "+15 Max HP & +5 Shield at start of battle",
    },
    "starlight_lens": {
        "id": "starlight_lens",
        "name": "Starlight Lens",
        "bonus_hp": 0,
        "bonus_focus": 20,
        "bonus_atk": 1,
        "bonus_crit": 0.05,
        "start_shield": 0,
        "regen_hp": 0,
        "regen_mp": 3,
        "color": (140, 205, 255),
        "perk": "+20 Max Focus, +1 ATK, +3 MP regen/turn",
    },
    "venom_charm": {
        "id": "venom_charm",
        "name": "Venom Fang Charm",
        "bonus_hp": 0,
        "bonus_focus": 0,
        "bonus_atk": 2,
        "bonus_crit": 0.10,
        "start_shield": 0,
        "regen_hp": 0,
        "regen_mp": 0,
        "color": (115, 225, 130),
        "perk": "+2 ATK & +10% Critical Chance",
    },
    "moon_ring": {
        "id": "moon_ring",
        "name": "Moonblossom Ring",
        "bonus_hp": 10,
        "bonus_focus": 10,
        "bonus_atk": 0,
        "bonus_crit": 0.0,
        "start_shield": 0,
        "regen_hp": 4,
        "regen_mp": 3,
        "color": (195, 165, 255),
        "perk": "+10 HP/MP & regenerate +4 HP / +3 MP each turn",
    },
    "dragon_talisman": {
        "id": "dragon_talisman",
        "name": "Dragonheart Talisman",
        "bonus_hp": 25,
        "bonus_focus": 0,
        "bonus_atk": 4,
        "bonus_crit": 0.06,
        "start_shield": 6,
        "regen_hp": 0,
        "regen_mp": 0,
        "color": (255, 155, 75),
        "perk": "+25 Max HP, +4 ATK, +6 Start Shield & Burn Immunity",
    },
    "bandit_bandana": {
        "id": "bandit_bandana",
        "name": "Cutthroat Bandana",
        "bonus_hp": 10,
        "bonus_focus": 5,
        "bonus_atk": 2,
        "bonus_crit": 0.08,
        "start_shield": 0,
        "regen_hp": 0,
        "regen_mp": 2,
        "color": (205, 95, 78),
        "perk": "+10 HP, +5 MP, +2 ATK, +8% Crit & +2 MP regen",
    },
    "barrow_amulet": {
        "id": "barrow_amulet",
        "name": "Barrow Amulet",
        "bonus_hp": 20,
        "bonus_focus": 10,
        "bonus_atk": 2,
        "bonus_crit": 0.04,
        "start_shield": 8,
        "regen_hp": 3,
        "regen_mp": 2,
        "color": (185, 165, 230),
        "perk": "+20 HP, +10 MP, +2 ATK, +8 Shield & +3 HP regen",
    },
    "glacier_pendant": {
        "id": "glacier_pendant",
        "name": "Glacier Pendant",
        "bonus_hp": 15,
        "bonus_focus": 20,
        "bonus_atk": 3,
        "bonus_crit": 0.10,
        "start_shield": 5,
        "regen_hp": 0,
        "regen_mp": 4,
        "color": (140, 225, 255),
        "perk": "+15 HP, +20 MP, +3 ATK, +10% Crit & +4 MP regen",
    },
}


CONSUMABLES = {
    "potion": {
        "id": "potion",
        "name": "Health Potion",
        "desc": "Restore +28 HP & +10 Focus.",
        "color": (225, 75, 95),
    },
    "tonic": {
        "id": "tonic",
        "name": "Focus Tonic",
        "desc": "Restore +35 Focus & +15% Crown Charge.",
        "color": (90, 175, 250),
    },
    "firebomb": {
        "id": "firebomb",
        "name": "Firebomb",
        "desc": "Deal 26 Fire DMG & inflict Burn x3.",
        "color": (255, 135, 55),
    },
    "frost_flask": {
        "id": "frost_flask",
        "name": "Frost Flask",
        "desc": "Deal 18 Frost DMG & Stun enemy for 1 turn.",
        "color": (125, 225, 255),
    },
    "iron_scroll": {
        "id": "iron_scroll",
        "name": "Iron Ward Scroll",
        "desc": "Gain +20 Shield & Guard for 2 turns.",
        "color": (135, 225, 220),
    },
    "elixir": {
        "id": "elixir",
        "name": "Elixir of Dawn",
        "desc": "Full HP/Focus restore & cleanse Burn/Poison/Weak.",
        "color": (255, 220, 110),
    },
}


SHOP_STOCK = [
    {"id": "potion", "kind": "consumable", "name": "Health Potion", "price": 22, "desc": "Restore +28 HP & +10 Focus."},
    {"id": "tonic", "kind": "consumable", "name": "Focus Tonic", "price": 28, "desc": "Restore +35 Focus in or out of battle."},
    {"id": "firebomb", "kind": "consumable", "name": "Firebomb", "price": 38, "desc": "Battle: 26 Fire DMG + Burn x3."},
    {"id": "frost_flask", "kind": "consumable", "name": "Frost Flask", "price": 45, "desc": "Battle: 18 Frost DMG + Stun."},
    {"id": "iron_scroll", "kind": "consumable", "name": "Iron Ward Scroll", "price": 42, "desc": "Battle: +20 Shield & Guard x2."},
    {"id": "elixir", "kind": "consumable", "name": "Elixir of Dawn", "price": 75, "desc": "Full HP/MP restore + cleanse debuffs."},
    {"id": "upgrade_atk", "kind": "stat", "name": "Royal Whetstone", "price": 80, "desc": "Permanently gain +2 Base Attack."},
    {"id": "upgrade_hp", "kind": "stat", "name": "Aegis Charm", "price": 90, "desc": "Permanently gain +15 Max HP & heal 15."},
    {"id": "upgrade_focus", "kind": "stat", "name": "Arcane Prism", "price": 85, "desc": "Permanently gain +20 Max Focus & restore 20 Focus."},
    {"id": "upgrade_crit", "kind": "stat", "name": "Falcon Charm", "price": 110, "desc": "Permanently gain +5% Critical Chance."},
]


SIDE_QUESTS = {
    "lyra_lens": {
        "id": "lyra_lens",
        "giver": "Archivist Lyra",
        "title": "Echoes of the Stars",
        "desc": "Defeat the Starlight Golem in the Astral Observatory and return to Lyra.",
        "target_enemy": "observatory",
        "reward_text": "+75 Gold, +60 XP, +1 Skill Point",
        "rewards": {"gold": 75, "xp": 60, "skill_points": 1},
    },
    "brokk_forge": {
        "id": "brokk_forge",
        "giver": "Master Smith Brokk",
        "title": "Rekindle the Anvil",
        "desc": "Slay the Slag Gargoyle in the Dwarven Forge and report to Brokk.",
        "target_enemy": "forge",
        "reward_text": "+85 Gold, +2 Firebombs, +55 XP",
        "rewards": {"gold": 85, "xp": 55, "consumables": {"firebomb": 2}},
    },
    "elara_garden": {
        "id": "elara_garden",
        "giver": "Sister Elara",
        "title": "Moonlit Purification",
        "desc": "Defeat the Moonlight Weaver in the Moonlit Conservatory.",
        "target_enemy": "garden",
        "reward_text": "Elixir of Dawn, +70 XP, +8 Max HP",
        "rewards": {"gold": 40, "xp": 70, "consumables": {"elixir": 1}, "max_health": 8},
    },
    "mira_camp": {
        "id": "mira_camp",
        "giver": "Smuggler Mira",
        "title": "No Honor Among Thieves",
        "desc": "Defeat the Bandit Brute in the Smugglers' Camp and report to Mira.",
        "target_enemy": "camp",
        "reward_text": "+70 Gold, Nightfang Dagger, +70 XP",
        "rewards": {"gold": 70, "xp": 70, "weapon": "nightfang"},
    },
    "orin_barrow": {
        "id": "orin_barrow",
        "giver": "Seer Orin",
        "title": "Restless Sleepers",
        "desc": "Lay the Barrow Wight to rest in the Forgotten Barrows, then return to Orin.",
        "target_enemy": "barrows",
        "reward_text": "+90 Gold, Barrow Amulet, +1 Skill Point, +90 XP",
        "rewards": {"gold": 90, "xp": 90, "skill_points": 1, "accessory": "barrow_amulet"},
    },
}


ACHIEVEMENTS = [
    {"id": "first_blood", "name": "First Blood", "desc": "Defeat your first guardian in the vault."},
    {"id": "treasure_hunter", "name": "Treasure Hunter", "desc": "Open 3 Treasure Chests."},
    {"id": "crate_smasher", "name": "Vault Breaker", "desc": "Smash 4 supply crates or urns."},
    {"id": "scholar", "name": "Scholar of Asteria", "desc": "Inspect at least 5 ancient Lore Tablets."},
    {"id": "arsenal", "name": "Master of Arms", "desc": "Collect all royal weapons."},
    {"id": "crit_master", "name": "Deadeye", "desc": "Land 12 Critical Hits in combat."},
    {"id": "untouchable", "name": "Untouchable", "desc": "Win a battle without losing any HP."},
    {"id": "vault_raider", "name": "Sunken Treasury", "desc": "Discover the secret Sunken Treasury."},
    {"id": "quest_hero", "name": "Oathkeeper", "desc": "Complete 2 NPC side quests."},
    {"id": "quest_master", "name": "Legend of the Realm", "desc": "Complete all 5 NPC side quests."},
    {"id": "accessorized", "name": "Relic Bearer", "desc": "Equip a powerful accessory."},
    {"id": "level_ten", "name": "Living Legend", "desc": "Reach Level 10."},
    {"id": "rich", "name": "Royal Fortune", "desc": "Earn 500 Gold in total."},
    {"id": "dragon_slayer", "name": "Depth Delver", "desc": "Slay the Magma Serpent in the Molten Depths."},
    {"id": "wyrmslayer", "name": "Wyrmslayer", "desc": "Slay the Ash Wyrm on the Ashen Throne."},
    {"id": "crownbearer", "name": "True Crownbearer", "desc": "Defeat the Crown Keeper and restore Asteria."},
]


SKILLS = {
    "power_strike": {
        "name": "Power Strike",
        "cost": 15,
        "description": "Heavy overhead cleave dealing high damage with a 40% chance to Stun the foe for 1 turn.",
        "prerequisite": None,
        "position": (180, 190),
        "color": (245, 120, 70),
        "tag": "OFFENSE",
    },
    "healing_light": {
        "name": "Healing Light",
        "cost": 18,
        "description": "Restore HP, cleanse Burn/Poison/Weakened debuffs, and apply 2 turns of Regeneration.",
        "prerequisite": None,
        "position": (180, 355),
        "color": (90, 220, 140),
        "tag": "SUPPORT",
    },
    "whirlwind": {
        "name": "Whirlwind",
        "cost": 22,
        "description": "Spinning twin-slash dealing heavy damage and applying Vulnerable (+25% damage taken for 2 turns).",
        "prerequisite": "power_strike",
        "position": (430, 130),
        "color": (110, 185, 250),
        "tag": "COMBO",
    },
    "ember_bolt": {
        "name": "Ember Bolt",
        "cost": 20,
        "description": "Hurl concentrated fire dealing magic damage and inflicting Burn for 3 turns.",
        "prerequisite": "power_strike",
        "position": (430, 255),
        "color": (255, 155, 55),
        "tag": "MAGIC",
    },
    "guardian_oath": {
        "name": "Guardian Oath",
        "cost": 20,
        "description": "Restore HP, raise a protective Shield barrier, and halve incoming damage.",
        "prerequisite": "healing_light",
        "position": (430, 385),
        "color": (125, 225, 215),
        "tag": "DEFENSE",
    },
    "shadow_step": {
        "name": "Shadow Step",
        "cost": 28,
        "description": "Vanish and strike with guaranteed Crit, then automatically Evade the enemy's next turn.",
        "prerequisite": "whirlwind",
        "position": (670, 195),
        "color": (185, 125, 245),
        "tag": "ULTIMATE",
    },
    "solar_flash": {
        "name": "Solar Flash",
        "cost": 30,
        "description": "Call a pillar of dawnfire: heavy radiant damage, Burn x3, heal 20% of max HP, and gain +10 Shield.",
        "prerequisite": "ember_bolt",
        "position": (670, 65),
        "color": (255, 215, 110),
        "tag": "RADIANT",
    },
    "frost_nova": {
        "name": "Frost Nova",
        "cost": 26,
        "description": "Burst of glacial magic: heavy Frost damage, 60% chance to Stun, and inflicts Chill (-20% enemy DMG for 2 turns).",
        "prerequisite": "guardian_oath",
        "position": (670, 350),
        "color": (140, 220, 255),
        "tag": "CONTROL",
    },
}

SKILL_ORDER = [
    "power_strike",
    "healing_light",
    "whirlwind",
    "ember_bolt",
    "guardian_oath",
    "shadow_step",
    "solar_flash",
    "frost_nova",
]


ROOMS = {
    "entrance": {
        "name": "The Broken Gate",
        "description": "The old kingdom's gate has stood silent for a century.",
        "color": (52, 63, 74),
        "floor_style": "stone_slate",
        "decor": "ruins",
        "map_pos": (2, 3),
        "obstacles": [
            pygame.Rect(150, 210, 72, 72),
            pygame.Rect(738, 210, 72, 72),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "courtyard",
                "spawn": (456, 425),
                "label": "COURTYARD",
                "requires": None,
            }
        ],
    },
    "courtyard": {
        "name": "Ashen Courtyard",
        "description": "A dead fountain marks the heart of the ruined capital.",
        "color": (68, 60, 56),
        "floor_style": "cobble",
        "decor": "courtyard",
        "map_pos": (2, 2),
        "obstacles": [
            pygame.Rect(425, 240, 110, 82),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "entrance",
                "spawn": (456, 155),
                "label": "GATE",
                "requires": None,
            },
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "library",
                "spawn": (830, 290),
                "label": "LIBRARY",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "armory",
                "spawn": (85, 290),
                "label": "ARMORY",
                "requires": None,
            },
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "forest",
                "spawn": (456, 425),
                "label": "FOREST",
                "requires": "library_key",
            },
            {
                "rect": pygame.Rect(0, 430, 30, 110),
                "destination": "crypt",
                "spawn": (830, 290),
                "label": "CRYPT",
                "requires": "armory_key",
            },
        ],
    },
    "library": {
        "name": "The Archivist's Library",
        "description": "Ancient records whisper of a crown and a forgotten oath.",
        "color": (64, 48, 70),
        "floor_style": "wood",
        "decor": "library",
        "map_pos": (1, 2),
        "obstacles": [
            pygame.Rect(110, 190, 90, 120),
            pygame.Rect(760, 190, 90, 120),
        ],
        "doors": [
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "courtyard",
                "spawn": (85, 290),
                "label": "COURTYARD",
                "requires": None,
            },
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "observatory",
                "spawn": (456, 425),
                "label": "OBSERVATORY",
                "requires": None,
                "requires_enemy": "library",
            },
        ],
    },
    "observatory": {
        "name": "The Astral Observatory",
        "description": "Cracked brass astrolabes map the constellations above fallen Asteria.",
        "color": (42, 52, 86),
        "floor_style": "astral",
        "decor": "observatory",
        "map_pos": (1, 1),
        "obstacles": [
            pygame.Rect(150, 205, 68, 68),
            pygame.Rect(742, 205, 68, 68),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "library",
                "spawn": (456, 155),
                "label": "LIBRARY",
                "requires": None,
            }
        ],
    },
    "armory": {
        "name": "The Royal Armory",
        "description": "The kingdom's weapons await a hero bold enough to claim them.",
        "color": (72, 60, 48),
        "floor_style": "iron",
        "decor": "armory",
        "map_pos": (3, 2),
        "obstacles": [
            pygame.Rect(140, 185, 76, 68),
            pygame.Rect(744, 185, 76, 68),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "courtyard",
                "spawn": (830, 290),
                "label": "COURTYARD",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "forge",
                "spawn": (85, 290),
                "label": "FORGE",
                "requires": None,
                "requires_enemy": "armory",
            },
        ],
    },
    "forge": {
        "name": "The Dwarven Forge",
        "description": "Molten rivers glow beneath ancient anvils where royal steel was born.",
        "color": (86, 46, 38),
        "floor_style": "obsidian",
        "decor": "forge",
        "map_pos": (4, 2),
        "obstacles": [
            pygame.Rect(150, 195, 70, 70),
            pygame.Rect(740, 195, 70, 70),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "armory",
                "spawn": (830, 290),
                "label": "ARMORY",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "depths",
                "spawn": (85, 290),
                "label": "DEPTHS",
                "requires": None,
                "requires_enemy": "forge",
            },
        ],
    },
    "forest": {
        "name": "The Whispering Forest",
        "description": "Black trees bend toward a shrine hidden beneath the boughs.",
        "color": (38, 74, 56),
        "floor_style": "moss",
        "decor": "forest",
        "map_pos": (2, 1),
        "obstacles": [
            pygame.Rect(150, 210, 62, 62),
            pygame.Rect(750, 210, 62, 62),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "courtyard",
                "spawn": (456, 155),
                "label": "COURTYARD",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "shrine",
                "spawn": (85, 290),
                "label": "SHRINE",
                "requires": None,
            },
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "hollow",
                "spawn": (456, 425),
                "label": "HOLLOW",
                "requires": None,
                "requires_enemy": "forest",
            },
        ],
    },
    "hollow": {
        "name": "The Blighted Hollow",
        "description": "Luminous spores drift between ancient roots twisted by dark magic.",
        "color": (34, 62, 52),
        "floor_style": "moss",
        "decor": "hollow",
        "map_pos": (2, 0),
        "obstacles": [
            pygame.Rect(145, 205, 66, 66),
            pygame.Rect(748, 205, 66, 66),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "forest",
                "spawn": (456, 155),
                "label": "FOREST",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "camp",
                "spawn": (85, 290),
                "label": "CAMP",
                "requires": None,
            },
        ],
    },
    "shrine": {
        "name": "Shrine of the First Oath",
        "description": "A sacred relic waits where the first guardian made a vow.",
        "color": (48, 70, 90),
        "floor_style": "marble",
        "decor": "shrine",
        "map_pos": (3, 1),
        "obstacles": [
            pygame.Rect(155, 195, 64, 64),
            pygame.Rect(740, 195, 64, 64),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "forest",
                "spawn": (830, 290),
                "label": "FOREST",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "garden",
                "spawn": (85, 290),
                "label": "GARDEN",
                "requires": None,
                "requires_enemy": "shrine",
            },
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "barrows",
                "spawn": (456, 425),
                "label": "BARROWS",
                "requires": None,
                "requires_enemy": "shrine",
            },
        ],
    },
    "garden": {
        "name": "Moonlit Conservatory",
        "description": "Silver blossoms bloom beneath a shattered glass dome.",
        "color": (44, 66, 84),
        "floor_style": "marble",
        "decor": "garden",
        "map_pos": (4, 1),
        "obstacles": [
            pygame.Rect(155, 195, 64, 64),
            pygame.Rect(740, 195, 64, 64),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "shrine",
                "spawn": (830, 290),
                "label": "SHRINE",
                "requires": None,
            },
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "caverns",
                "spawn": (85, 290),
                "label": "CAVERNS",
                "requires": None,
            },
        ],
    },
    "crypt": {
        "name": "The King's Crypt",
        "description": "Stone faces watch over a road that leads to the throne.",
        "color": (56, 56, 68),
        "floor_style": "crypt",
        "decor": "crypt",
        "map_pos": (0, 3),
        "obstacles": [
            pygame.Rect(140, 205, 68, 96),
            pygame.Rect(752, 205, 68, 96),
        ],
        "doors": [
            {
                "rect": pygame.Rect(930, 220, 30, 160),
                "destination": "courtyard",
                "spawn": (95, 445),
                "label": "COURTYARD",
                "requires": None,
            },
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "throne",
                "spawn": (456, 425),
                "label": "THRONE",
                "requires": "forest_relic",
            },
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "vault",
                "spawn": (456, 155),
                "label": "TREASURY",
                "requires": None,
                "requires_enemy": "crypt",
            },
        ],
    },
    "vault": {
        "name": "The Sunken Treasury",
        "description": "A hidden royal vault glitters with forgotten gold and cursed steel.",
        "color": (68, 62, 42),
        "floor_style": "cobble",
        "decor": "vault",
        "map_pos": (1, 3),
        "obstacles": [
            pygame.Rect(150, 200, 68, 68),
            pygame.Rect(742, 200, 68, 68),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "crypt",
                "spawn": (456, 425),
                "label": "CRYPT",
                "requires": None,
            }
        ],
    },
    "throne": {
        "name": "The Ashen Throne",
        "description": "The fallen king's throne burns with a curse that will not die.",
        "color": (84, 50, 46),
        "floor_style": "obsidian",
        "decor": "throne",
        "map_pos": (0, 2),
        "obstacles": [
            pygame.Rect(160, 210, 68, 68),
            pygame.Rect(732, 210, 68, 68),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "crypt",
                "spawn": (456, 155),
                "label": "CRYPT",
                "requires": None,
            },
            {
                "rect": pygame.Rect(380, 90, 200, 30),
                "destination": "sanctum",
                "spawn": (456, 425),
                "label": "SANCTUM",
                "requires": "crown_key",
            },
        ],
    },
    "sanctum": {
        "name": "The Crown Sanctum",
        "description": "The Shattered Crown waits above a battlefield of broken promises.",
        "color": (68, 52, 92),
        "floor_style": "astral",
        "decor": "sanctum",
        "map_pos": (0, 1),
        "obstacles": [
            pygame.Rect(165, 200, 66, 66),
            pygame.Rect(729, 200, 66, 66),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "throne",
                "spawn": (456, 155),
                "label": "THRONE",
                "requires": None,
            }
        ],
    },
    "camp": {
        "name": "The Smugglers' Camp",
        "description": "Lanterns swing between stolen wagons where cutthroats barter in the dark.",
        "color": (74, 62, 46),
        "floor_style": "wood",
        "decor": "camp",
        "map_pos": (3, 0),
        "obstacles": [
            pygame.Rect(150, 195, 66, 66),
            pygame.Rect(742, 195, 66, 66),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "hollow",
                "spawn": (830, 290),
                "label": "HOLLOW",
                "requires": None,
            }
        ],
    },
    "barrows": {
        "name": "The Forgotten Barrows",
        "description": "Weathered burial mounds breathe cold mist beneath a starless sky.",
        "color": (56, 60, 74),
        "floor_style": "crypt",
        "decor": "barrows",
        "map_pos": (4, 0),
        "obstacles": [
            pygame.Rect(140, 200, 70, 72),
            pygame.Rect(750, 200, 70, 72),
        ],
        "doors": [
            {
                "rect": pygame.Rect(380, 540, 200, 30),
                "destination": "shrine",
                "spawn": (456, 175),
                "label": "SHRINE",
                "requires": None,
            }
        ],
    },
    "caverns": {
        "name": "The Glacier Caverns",
        "description": "Blue ice grooves every wall, and frozen warriors watch from the frost.",
        "color": (46, 72, 96),
        "floor_style": "stone_slate",
        "decor": "caverns",
        "map_pos": (5, 1),
        "obstacles": [
            pygame.Rect(150, 200, 66, 66),
            pygame.Rect(740, 200, 66, 66),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "garden",
                "spawn": (830, 290),
                "label": "GARDEN",
                "requires": None,
            }
        ],
    },
    "depths": {
        "name": "The Molten Depths",
        "description": "Rivers of fire snake beneath the forge where an ancient serpent sleeps.",
        "color": (86, 44, 36),
        "floor_style": "obsidian",
        "decor": "depths",
        "map_pos": (5, 2),
        "obstacles": [
            pygame.Rect(150, 200, 68, 68),
            pygame.Rect(740, 200, 68, 68),
        ],
        "doors": [
            {
                "rect": pygame.Rect(0, 220, 30, 160),
                "destination": "forge",
                "spawn": (830, 290),
                "label": "FORGE",
                "requires": None,
            }
        ],
    },
}


ROOM_ITEMS = {
    "entrance": [
        {
            "name": "Merchant Vance",
            "kind": "merchant",
            "npc_id": "vance",
            "rect": pygame.Rect(155, 410, 44, 50),
            "color": (245, 205, 90),
        },
        {
            "name": "Traveler's Potion",
            "kind": "potion",
            "rect": pygame.Rect(700, 390, 32, 32),
            "color": (225, 75, 85),
        },
        {
            "name": "Gatekeeper's Plaque",
            "kind": "lore",
            "lore_id": "gate_plaque",
            "lore_text": "Inscription: 'Let the last Crownbearer press SPACE to dash past shadow, and K to awaken ancestral arts.'",
            "rect": pygame.Rect(245, 360, 34, 34),
            "color": (135, 185, 230),
        },
        {
            "name": "Supply Crate",
            "kind": "crate",
            "loot": "gold_15",
            "rect": pygame.Rect(760, 445, 34, 34),
            "color": (175, 125, 75),
        },
    ],
    "courtyard": [
        {
            "name": "Purified Fountain",
            "kind": "fountain",
            "requires_enemy": "courtyard",
            "rect": pygame.Rect(462, 336, 36, 36),
            "color": (95, 210, 245),
        },
        {
            "name": "Weathered Urn",
            "kind": "crate",
            "loot": "tonic",
            "rect": pygame.Rect(175, 175, 32, 32),
            "color": (165, 145, 125),
        },
        {
            "name": "Courtyard Chest",
            "kind": "chest",
            "requires_enemy": "courtyard",
            "loot": "gold_30_potion",
            "rect": pygame.Rect(760, 175, 40, 34),
            "color": (235, 185, 75),
        },
        {
            "name": "Iron Signet",
            "kind": "accessory",
            "accessory": "iron_signet",
            "requires_enemy": "courtyard",
            "rect": pygame.Rect(245, 370, 32, 32),
            "color": (180, 195, 215),
        },
    ],
    "library": [
        {
            "name": "Archivist Lyra",
            "kind": "npc",
            "npc_id": "lyra",
            "quest": "lyra_lens",
            "rect": pygame.Rect(110, 435, 44, 50),
            "color": (165, 140, 235),
        },
        {
            "name": "Library Key",
            "kind": "key",
            "item_id": "library_key",
            "rect": pygame.Rect(240, 250, 34, 34),
            "color": (245, 210, 75),
        },
        {
            "name": "Health Potion",
            "kind": "potion",
            "rect": pygame.Rect(650, 420, 32, 32),
            "color": (225, 75, 85),
        },
        {
            "name": "Arcane Crystal",
            "kind": "focus_crystal",
            "rect": pygame.Rect(260, 425, 32, 32),
            "color": (110, 185, 255),
        },
        {
            "name": "Archivist's Journal",
            "kind": "lore",
            "lore_id": "archivist_journal",
            "lore_text": "Note: 'The Ash Wyrm fears cold steel and focused strikes. Seek the First Oath beyond the Whispering Forest.'",
            "rect": pygame.Rect(650, 230, 34, 34),
            "color": (165, 145, 225),
        },
        {
            "name": "Scroll Crate",
            "kind": "crate",
            "loot": "iron_scroll",
            "rect": pygame.Rect(330, 165, 34, 34),
            "color": (175, 125, 75),
        },
    ],
    "observatory": [
        {
            "name": "Starlight Lens",
            "kind": "accessory",
            "accessory": "starlight_lens",
            "requires_enemy": "observatory",
            "rect": pygame.Rect(462, 220, 36, 36),
            "color": (140, 205, 255),
        },
        {
            "name": "Astronomer's Chart",
            "kind": "lore",
            "lore_id": "star_chart",
            "lore_text": "Star Chart: 'When the Crown shattered, a third shard fell into the Dwarven Forge below the Armory.'",
            "rect": pygame.Rect(245, 380, 34, 34),
            "color": (145, 195, 245),
        },
        {
            "name": "Celestial Chest",
            "kind": "chest",
            "requires_enemy": "observatory",
            "loot": "frost_chest",
            "rect": pygame.Rect(685, 375, 40, 34),
            "color": (135, 210, 255),
        },
    ],
    "armory": [
        {
            "name": "Armory Key",
            "kind": "key",
            "item_id": "armory_key",
            "rect": pygame.Rect(220, 320, 34, 34),
            "color": (245, 210, 75),
        },
        {
            "name": "Guardian Axe",
            "kind": "weapon",
            "weapon": "guardian_axe",
            "rect": pygame.Rect(480, 365, 38, 38),
            "color": (195, 210, 230),
        },
        {
            "name": "Health Potion",
            "kind": "potion",
            "rect": pygame.Rect(720, 420, 32, 32),
            "color": (225, 75, 85),
        },
        {
            "name": "Heart Crystal",
            "kind": "heart_crystal",
            "rect": pygame.Rect(720, 285, 32, 32),
            "color": (245, 105, 135),
        },
        {
            "name": "Munitions Crate",
            "kind": "crate",
            "loot": "firebomb",
            "rect": pygame.Rect(220, 430, 34, 34),
            "color": (175, 125, 75),
        },
    ],
    "forge": [
        {
            "name": "Master Smith Brokk",
            "kind": "npc",
            "npc_id": "brokk",
            "quest": "brokk_forge",
            "rect": pygame.Rect(120, 415, 44, 50),
            "color": (235, 145, 75),
        },
        {
            "name": "Forgebreaker Maul",
            "kind": "weapon",
            "weapon": "forge_maul",
            "requires_enemy": "forge",
            "rect": pygame.Rect(462, 225, 40, 40),
            "color": (255, 175, 95),
        },
        {
            "name": "Forgemaster's Rune",
            "kind": "lore",
            "lore_id": "forge_rune",
            "lore_text": "Inscription: 'True royal steel only sings when tempered thrice in dragon-ash.'",
            "rect": pygame.Rect(720, 390, 34, 34),
            "color": (235, 155, 95),
        },
        {
            "name": "Slag Crate",
            "kind": "crate",
            "loot": "gold_35",
            "rect": pygame.Rect(735, 290, 34, 34),
            "color": (155, 115, 75),
        },
    ],
    "forest": [
        {
            "name": "Hunter's Bow",
            "kind": "weapon",
            "weapon": "hunter_bow",
            "rect": pygame.Rect(240, 340, 38, 38),
            "color": (195, 145, 85),
        },
        {
            "name": "Health Potion",
            "kind": "potion",
            "rect": pygame.Rect(700, 420, 32, 32),
            "color": (225, 75, 85),
        },
        {
            "name": "Whetstone",
            "kind": "whetstone",
            "rect": pygame.Rect(250, 440, 32, 32),
            "color": (220, 185, 125),
        },
        {
            "name": "Ranger's Chest",
            "kind": "chest",
            "requires_enemy": "forest",
            "loot": "gold_45_tonic",
            "rect": pygame.Rect(720, 165, 40, 34),
            "color": (235, 185, 75),
        },
    ],
    "hollow": [
        {
            "name": "Venom Fang Charm",
            "kind": "accessory",
            "accessory": "venom_charm",
            "requires_enemy": "hollow",
            "rect": pygame.Rect(462, 210, 36, 36),
            "color": (115, 225, 130),
        },
        {
            "name": "Blighted Chest",
            "kind": "chest",
            "requires_enemy": "hollow",
            "loot": "elixir_bundle",
            "rect": pygame.Rect(700, 340, 40, 34),
            "color": (135, 215, 125),
        },
        {
            "name": "Hollow Tablet",
            "kind": "lore",
            "lore_id": "hollow_tablet",
            "lore_text": "Carving: 'Even the roots remember the First Oath; poison bows before Dawn's Elixir.'",
            "rect": pygame.Rect(235, 340, 34, 34),
            "color": (125, 205, 155),
        },
    ],
    "shrine": [
        {
            "name": "Relic of the First Oath",
            "kind": "relic",
            "item_id": "forest_relic",
            "rect": pygame.Rect(460, 210, 42, 42),
            "color": (95, 220, 240),
        },
        {
            "name": "Ember Staff",
            "kind": "weapon",
            "weapon": "ember_staff",
            "rect": pygame.Rect(680, 390, 38, 38),
            "color": (255, 135, 55),
        },
        {
            "name": "Sanctuary Altar",
            "kind": "fountain",
            "requires_enemy": "shrine",
            "rect": pygame.Rect(240, 390, 36, 36),
            "color": (120, 235, 200),
        },
    ],
    "garden": [
        {
            "name": "Sister Elara",
            "kind": "npc",
            "npc_id": "elara",
            "quest": "elara_garden",
            "rect": pygame.Rect(125, 420, 44, 50),
            "color": (145, 235, 220),
        },
        {
            "name": "Frostbite Spear",
            "kind": "weapon",
            "weapon": "frost_spear",
            "requires_enemy": "garden",
            "rect": pygame.Rect(685, 225, 38, 38),
            "color": (125, 220, 255),
        },
        {
            "name": "Moonblossom Ring",
            "kind": "accessory",
            "accessory": "moon_ring",
            "requires_enemy": "garden",
            "rect": pygame.Rect(462, 215, 36, 36),
            "color": (195, 165, 255),
        },
        {
            "name": "Conservatory Plaque",
            "kind": "lore",
            "lore_id": "garden_plaque",
            "lore_text": "Plaque: 'Queen Isolde planted these silver blossoms to honor the Crownbearer's return.'",
            "rect": pygame.Rect(695, 415, 34, 34),
            "color": (175, 205, 245),
        },
    ],
    "crypt": [
        {
            "name": "Health Potion",
            "kind": "potion",
            "rect": pygame.Rect(220, 420, 32, 32),
            "color": (225, 75, 85),
        },
        {
            "name": "Crown Blade",
            "kind": "weapon",
            "weapon": "crown_blade",
            "rect": pygame.Rect(710, 330, 40, 40),
            "color": (255, 215, 95),
        },
        {
            "name": "King's Epitaph",
            "kind": "lore",
            "lore_id": "kings_epitaph",
            "lore_text": "Epitaph: 'Here rests King Aldric, who shattered the Crown rather than yield it to the Wyrm.'",
            "rect": pygame.Rect(220, 320, 34, 34),
            "color": (190, 185, 215),
        },
        {
            "name": "Reliquary Urn",
            "kind": "crate",
            "loot": "gold_35",
            "rect": pygame.Rect(710, 430, 32, 32),
            "color": (165, 145, 125),
        },
    ],
    "vault": [
        {
            "name": "Royal Treasury Chest",
            "kind": "chest",
            "requires_enemy": "vault",
            "loot": "vault_jackpot",
            "rect": pygame.Rect(460, 225, 44, 38),
            "color": (255, 215, 85),
        },
        {
            "name": "Dragonheart Talisman",
            "kind": "accessory",
            "accessory": "dragon_talisman",
            "requires_enemy": "vault",
            "rect": pygame.Rect(462, 390, 36, 36),
            "color": (255, 155, 75),
        },
        {
            "name": "Aegis Crystal",
            "kind": "heart_crystal",
            "requires_enemy": "vault",
            "rect": pygame.Rect(250, 375, 34, 34),
            "color": (245, 105, 135),
        },
        {
            "name": "Ancient Whetstone",
            "kind": "whetstone",
            "requires_enemy": "vault",
            "rect": pygame.Rect(680, 375, 34, 34),
            "color": (220, 185, 125),
        },
    ],
    "throne": [
        {
            "name": "Crown Key",
            "kind": "key",
            "item_id": "crown_key",
            "requires_enemy": "throne",
            "rect": pygame.Rect(460, 220, 42, 42),
            "color": (255, 215, 95),
        },
        {
            "name": "Royal Potion",
            "kind": "potion",
            "rect": pygame.Rect(720, 420, 32, 32),
            "color": (225, 75, 85),
        },
    ],
    "sanctum": [
        {
            "name": "The Shattered Crown",
            "kind": "crown",
            "requires_enemy": "sanctum",
            "rect": pygame.Rect(456, 210, 48, 48),
            "color": (255, 215, 95),
        }
    ],
    "camp": [
        {
            "name": "Smuggler Mira",
            "kind": "npc",
            "npc_id": "mira",
            "quest": "mira_camp",
            "rect": pygame.Rect(125, 420, 44, 50),
            "color": (215, 135, 80),
        },
        {
            "name": "Cutthroat Bandana",
            "kind": "accessory",
            "accessory": "bandit_bandana",
            "requires_enemy": "camp",
            "rect": pygame.Rect(462, 212, 36, 36),
            "color": (205, 95, 78),
        },
        {
            "name": "Cutthroat's Chest",
            "kind": "chest",
            "requires_enemy": "camp",
            "loot": "camp_chest",
            "rect": pygame.Rect(690, 355, 40, 34),
            "color": (235, 185, 75),
        },
        {
            "name": "Smugglers' Ledger",
            "kind": "lore",
            "lore_id": "camp_ledger",
            "lore_text": "Ledger: 'Mira's crew sold barrow silver to the Forge. The Wight beneath the shrine pays in cold iron and colder curses.'",
            "rect": pygame.Rect(245, 365, 34, 34),
            "color": (205, 160, 120),
        },
        {
            "name": "Contraband Crate",
            "kind": "crate",
            "loot": "firebomb",
            "rect": pygame.Rect(700, 430, 34, 34),
            "color": (175, 125, 75),
        },
    ],
    "barrows": [
        {
            "name": "Seer Orin",
            "kind": "npc",
            "npc_id": "orin",
            "quest": "orin_barrow",
            "rect": pygame.Rect(125, 420, 44, 50),
            "color": (150, 175, 235),
        },
        {
            "name": "Barrow Chest",
            "kind": "chest",
            "requires_enemy": "barrows",
            "loot": "barrow_chest",
            "rect": pygame.Rect(690, 360, 40, 34),
            "color": (200, 180, 240),
        },
        {
            "name": "Arcane Crystal",
            "kind": "focus_crystal",
            "rect": pygame.Rect(245, 420, 32, 32),
            "color": (110, 185, 255),
        },
        {
            "name": "Barrow Tablet",
            "kind": "lore",
            "lore_id": "barrow_tablet",
            "lore_text": "Carving: 'Three crowns were broken here: one of gold, one of iron, and one of shadow. Only the bearer of all three may rule.'",
            "rect": pygame.Rect(240, 340, 34, 34),
            "color": (160, 175, 220),
        },
        {
            "name": "Tribute Crate",
            "kind": "crate",
            "loot": "iron_scroll",
            "rect": pygame.Rect(650, 420, 34, 34),
            "color": (175, 125, 75),
        },
    ],
    "caverns": [
        {
            "name": "Glacier Edge",
            "kind": "weapon",
            "weapon": "glacier_edge",
            "requires_enemy": "caverns",
            "rect": pygame.Rect(462, 220, 40, 40),
            "color": (150, 230, 255),
        },
        {
            "name": "Glacier Pendant",
            "kind": "accessory",
            "accessory": "glacier_pendant",
            "requires_enemy": "caverns",
            "rect": pygame.Rect(690, 340, 36, 36),
            "color": (140, 225, 255),
        },
        {
            "name": "Icebound Chest",
            "kind": "chest",
            "requires_enemy": "caverns",
            "loot": "cave_chest",
            "rect": pygame.Rect(240, 370, 40, 34),
            "color": (170, 220, 255),
        },
        {
            "name": "The Frozen Vow",
            "kind": "lore",
            "lore_id": "frozen_vow",
            "lore_text": "Inscription: 'Here a royal knight swore to guard the glacier until the Crownbearer returns. The cold kept his oath alive, and his fury too.'",
            "rect": pygame.Rect(690, 420, 34, 34),
            "color": (160, 210, 245),
        },
        {
            "name": "Frost Crate",
            "kind": "crate",
            "loot": "frost_flask",
            "rect": pygame.Rect(260, 270, 34, 34),
            "color": (175, 125, 75),
        },
    ],
    "depths": [
        {
            "name": "Molten Chest",
            "kind": "chest",
            "requires_enemy": "depths",
            "loot": "depths_chest",
            "rect": pygame.Rect(460, 225, 44, 38),
            "color": (255, 190, 90),
        },
        {
            "name": "Heart Crystal",
            "kind": "heart_crystal",
            "requires_enemy": "depths",
            "rect": pygame.Rect(460, 390, 34, 34),
            "color": (245, 105, 135),
        },
        {
            "name": "Ancient Whetstone",
            "kind": "whetstone",
            "requires_enemy": "depths",
            "rect": pygame.Rect(700, 380, 34, 34),
            "color": (220, 185, 125),
        },
        {
            "name": "Primordial Rune",
            "kind": "lore",
            "lore_id": "primordial_rune",
            "lore_text": "Rune: 'The serpent below the forge was born from the first ember of Asteria. Its heart still keeps the kingdom's fire alive.'",
            "rect": pygame.Rect(240, 380, 34, 34),
            "color": (245, 160, 110),
        },
        {
            "name": "Ember Crate",
            "kind": "crate",
            "loot": "gold_45_tonic",
            "rect": pygame.Rect(680, 430, 34, 34),
            "color": (175, 125, 75),
        },
    ],
}


ENEMIES = {
    "courtyard": {
        "name": "Cinder Rat",
        "health": 38,
        "max_health": 38,
        "attack": 8,
        "experience": 26,
        "gold": 20,
        "skill_name": "Flame Dash",
        "skill_damage": 13,
        "skill_chance": 0.40,
        "status_effect": "burn",
        "rect": pygame.Rect(456, 345, 50, 50),
        "color": (175, 95, 65),
        "kind": "rat",
        "boss": False,
        "taunt": "Sparks hiss from its charred whiskers!",
        "lore": "Swollen scavengers warped by the Ash Wyrm's lingering embers. Their Flame Dash ignites Burn.",
    },
    "library": {
        "name": "Book Slime",
        "health": 54,
        "max_health": 54,
        "attack": 9,
        "experience": 34,
        "gold": 26,
        "skill_name": "Ink Splash",
        "skill_damage": 15,
        "skill_chance": 0.44,
        "status_effect": "weak",
        "rect": pygame.Rect(455, 290, 54, 54),
        "color": (75, 185, 110),
        "kind": "slime",
        "boss": False,
        "taunt": "Lost pages swirl inside its translucent body!",
        "lore": "Living arcane ink that absorbed centuries of royal archives. Ink Splash weakens attacks.",
    },
    "observatory": {
        "name": "Starlight Golem",
        "health": 84,
        "max_health": 84,
        "attack": 12,
        "experience": 54,
        "gold": 42,
        "skill_name": "Astral Beam",
        "skill_damage": 20,
        "skill_chance": 0.48,
        "status_effect": "shield",
        "rect": pygame.Rect(450, 285, 62, 62),
        "color": (120, 165, 240),
        "kind": "golem",
        "boss": False,
        "taunt": "Runic rings hum with blinding starlight!",
        "lore": "An ancient sentinel forged from meteorite iron to guard Asteria's celestial charts.",
    },
    "armory": {
        "name": "Royal Guard",
        "health": 74,
        "max_health": 74,
        "attack": 12,
        "experience": 46,
        "gold": 35,
        "skill_name": "Shield Bash",
        "skill_damage": 19,
        "skill_chance": 0.46,
        "status_effect": "shield",
        "rect": pygame.Rect(455, 285, 54, 54),
        "color": (135, 148, 168),
        "kind": "guard",
        "boss": False,
        "taunt": "Its rusted halberd slams against the iron floor!",
        "lore": "Animated armor still bound by duty to challenge all intruders.",
    },
    "forge": {
        "name": "Slag Gargoyle",
        "health": 106,
        "max_health": 106,
        "attack": 14,
        "experience": 66,
        "gold": 52,
        "skill_name": "Molten Slam",
        "skill_damage": 24,
        "skill_chance": 0.50,
        "status_effect": "burn",
        "rect": pygame.Rect(448, 280, 66, 64),
        "color": (185, 85, 55),
        "kind": "gargoyle",
        "boss": False,
        "taunt": "Cinders drip from its cracked stone wings!",
        "lore": "A living forge-statue animated by trapped dragonfire.",
    },
    "forest": {
        "name": "Fang Wolf",
        "health": 92,
        "max_health": 92,
        "attack": 14,
        "experience": 60,
        "gold": 44,
        "skill_name": "Pouncing Bite",
        "skill_damage": 22,
        "skill_chance": 0.48,
        "status_effect": "poison",
        "rect": pygame.Rect(455, 290, 56, 56),
        "color": (95, 125, 95),
        "kind": "wolf",
        "boss": False,
        "taunt": "Emerald eyes gleam through the mist!",
        "lore": "A silent predator prowling the overgrown courtyard boughs.",
    },
    "hollow": {
        "name": "Spore Stalker",
        "health": 126,
        "max_health": 126,
        "attack": 16,
        "experience": 80,
        "gold": 62,
        "skill_name": "Venom Spores",
        "skill_damage": 25,
        "skill_chance": 0.52,
        "status_effect": "poison",
        "rect": pygame.Rect(448, 280, 68, 66),
        "color": (85, 155, 95),
        "kind": "treant",
        "boss": False,
        "taunt": "Toxic green clouds burst from its bark!",
        "lore": "Ancient root-spirit corrupted by centuries of unchecked blight.",
    },
    "shrine": {
        "name": "Oathbound Shade",
        "health": 118,
        "max_health": 118,
        "attack": 16,
        "experience": 78,
        "gold": 54,
        "skill_name": "Soul Drain",
        "skill_damage": 26,
        "skill_chance": 0.52,
        "status_effect": "weak",
        "rect": pygame.Rect(455, 290, 58, 58),
        "color": (130, 95, 200),
        "kind": "shade",
        "boss": False,
        "taunt": "An ancestral voice tests your resolve!",
        "lore": "Spirit of the First Guardian, testing if the bloodline remains worthy.",
    },
    "garden": {
        "name": "Moonlight Weaver",
        "health": 140,
        "max_health": 140,
        "attack": 17,
        "experience": 92,
        "gold": 68,
        "skill_name": "Lunar Frost",
        "skill_damage": 28,
        "skill_chance": 0.54,
        "status_effect": "weak",
        "rect": pygame.Rect(446, 282, 68, 64),
        "color": (155, 185, 245),
        "kind": "weaver",
        "boss": False,
        "taunt": "Luminous silver wings shimmer in the dark conservatory!",
        "lore": "An ethereal frost-moth spirit spun from moonbeams and winter magic.",
    },
    "crypt": {
        "name": "Bone Knight",
        "health": 154,
        "max_health": 154,
        "attack": 18,
        "experience": 100,
        "gold": 72,
        "skill_name": "Grave Cleave",
        "skill_damage": 30,
        "skill_chance": 0.54,
        "status_effect": "weak",
        "rect": pygame.Rect(455, 285, 60, 60),
        "color": (200, 198, 178),
        "kind": "skeleton",
        "boss": False,
        "taunt": "Pale blue fire flickers inside an empty helm!",
        "lore": "An undead champion guarding the seal to both Treasury and Throne.",
    },
    "vault": {
        "name": "Vault Mimic",
        "health": 184,
        "max_health": 184,
        "attack": 20,
        "experience": 120,
        "gold": 110,
        "skill_name": "Gilded Chomp",
        "skill_damage": 32,
        "skill_chance": 0.56,
        "status_effect": "poison",
        "rect": pygame.Rect(448, 285, 68, 62),
        "color": (215, 165, 55),
        "kind": "mimic",
        "boss": True,
        "taunt": "The gilded coffer snaps open with rows of iron teeth!",
        "enrage_text": "The Vault Mimic spits molten gold coins in fury!",
        "lore": "A greedy vault beast disguised among Asteria's sunken riches.",
    },
    "throne": {
        "name": "Ash Wyrm",
        "health": 236,
        "max_health": 236,
        "attack": 22,
        "experience": 150,
        "gold": 130,
        "skill_name": "Cinder Breath",
        "skill_damage": 36,
        "skill_chance": 0.60,
        "status_effect": "burn",
        "rect": pygame.Rect(430, 275, 92, 92),
        "color": (220, 88, 55),
        "kind": "wyrm",
        "boss": True,
        "taunt": "Molten ash erupts across the throne room!",
        "enrage_text": "The Ash Wyrm roars, its molten scales flaring crimson!",
        "lore": "The draconic terror that scorched Asteria's throne a century ago.",
    },
    "sanctum": {
        "name": "Crown Keeper",
        "health": 320,
        "max_health": 320,
        "attack": 26,
        "experience": 220,
        "gold": 200,
        "skill_name": "Royal Judgment",
        "skill_damage": 42,
        "skill_chance": 0.64,
        "status_effect": "burn",
        "rect": pygame.Rect(425, 265, 104, 104),
        "color": (175, 120, 240),
        "kind": "keeper",
        "boss": True,
        "taunt": "The Crown Keeper raises twin blades of starlight!",
        "enrage_text": "The Crown Keeper unleashes the full radiance of the Shattered Crown!",
        "lore": "Eternal sentinel forged from the Shattered Crown's astral core.",
    },
    "camp": {
        "name": "Bandit Brute",
        "health": 122,
        "max_health": 122,
        "attack": 15,
        "experience": 82,
        "gold": 66,
        "skill_name": "Crowbar Crush",
        "skill_damage": 24,
        "skill_chance": 0.50,
        "status_effect": "weak",
        "rect": pygame.Rect(455, 285, 58, 58),
        "color": (170, 110, 75),
        "kind": "bandit",
        "boss": False,
        "taunt": "A scarred brute swings a stolen iron bar!",
        "lore": "A deserter who turned to banditry when the kingdom fell. His Crowbar Crush weakens your guard.",
    },
    "barrows": {
        "name": "Barrow Wight",
        "health": 142,
        "max_health": 142,
        "attack": 17,
        "experience": 96,
        "gold": 78,
        "skill_name": "Grave Chill",
        "skill_damage": 26,
        "skill_chance": 0.52,
        "status_effect": "weak",
        "rect": pygame.Rect(450, 282, 62, 62),
        "color": (120, 165, 160),
        "kind": "wight",
        "boss": False,
        "taunt": "Cold mist pours from the barrow's broken seal!",
        "lore": "A forgotten king's thane who cannot rest while treasure lies unclaimed.",
    },
    "caverns": {
        "name": "Frost Revenant",
        "health": 168,
        "max_health": 168,
        "attack": 18,
        "experience": 114,
        "gold": 92,
        "skill_name": "Glacial Howl",
        "skill_damage": 28,
        "skill_chance": 0.54,
        "status_effect": "weak",
        "rect": pygame.Rect(448, 280, 66, 64),
        "color": (150, 205, 245),
        "kind": "revenant",
        "boss": False,
        "taunt": "Frozen armor creaks as blue fire ignites its eyes!",
        "lore": "A knight entombed in glacier ice, still swinging a blade of blue frost.",
    },
    "depths": {
        "name": "Magma Serpent",
        "health": 215,
        "max_health": 215,
        "attack": 22,
        "experience": 165,
        "gold": 130,
        "skill_name": "Pyroclasm",
        "skill_damage": 34,
        "skill_chance": 0.58,
        "status_effect": "burn",
        "rect": pygame.Rect(430, 275, 92, 86),
        "color": (235, 100, 50),
        "kind": "serpent",
        "boss": True,
        "taunt": "The molten floor splits as a burning serpent rises!",
        "enrage_text": "The Magma Serpent erupts, its scales blazing white-hot!",
        "lore": "The ancient wyrm that first heated Brokk's forge, sleeping beneath the anvil.",
    },
}


STORY = {
    "prologue": {
        "title": "Prologue: The Broken Crown",
        "text": (
            "A century ago, the kingdom of Asteria fell when the Shattered "
            "Crown was stolen from the royal sanctum. Its pieces scattered "
            "across the land, and monsters filled the empty halls. You are "
            "the last Crownbearer, sworn to recover the relic and restore "
            "the kingdom. The road begins at the Broken Gate."
        ),
    },
    "entrance": {
        "title": "Chapter I: The Broken Gate",
        "text": (
            "You step beneath the broken arch. Merchant Vance tends a small "
            "lantern beside the stones, offering supplies to brave heirs. Beyond "
            "the gate, the Ashen Courtyard waits."
        ),
    },
    "courtyard": {
        "title": "Chapter II: The Ashen Courtyard",
        "text": (
            "The fountain has run dry. Four paths branch from the courtyard: "
            "the library, armory, forest, and crypt. The Archivist's records "
            "may reveal the route to the forest, while the royal armory "
            "holds the key to the crypt."
        ),
    },
    "library": {
        "title": "Chapter III: The Archivist",
        "text": (
            "The library is alive with ink and memory. Archivist Lyra still "
            "watches from the shelves, hoping someone will reclaim the Astral "
            "Observatory above and recover the First Oath."
        ),
    },
    "observatory": {
        "title": "Side Chapter: The Astral Observatory",
        "text": (
            "Broken glass scatters beneath a dome of painted stars. A Starlight "
            "Golem orbits an ancient telescope, guarding the Starlight Lens."
        ),
    },
    "armory": {
        "title": "Chapter IV: The Royal Arms",
        "text": (
            "The armory's weapons are still sharp. A Royal Guard challenges "
            "you, yet the armor bears the mark of your ancestor. Beyond its "
            "post lies the heat of the Dwarven Forge."
        ),
    },
    "forge": {
        "title": "Side Chapter: The Dwarven Forge",
        "text": (
            "Rivers of ember illuminate Master Smith Brokk's old workshop. "
            "Defeat the Slag Gargoyle and Brokk can temper your weapons to "
            "legendary sharpness."
        ),
    },
    "forest": {
        "title": "Chapter V: The Whispering Forest",
        "text": (
            "The forest has no birds, only whispers. A Fang Wolf hunts among "
            "the trees. East lies the Shrine of the First Oath, while north "
            "leads into the Blighted Hollow."
        ),
    },
    "hollow": {
        "title": "Side Chapter: The Blighted Hollow",
        "text": (
            "Roots twist around forgotten spoils. A Spore Stalker rises from "
            "the moss, guarding a potent Venom Fang Charm."
        ),
    },
    "shrine": {
        "title": "Chapter VI: The First Oath",
        "text": (
            "An Oathbound Shade rises from the altar. It speaks in the voice "
            "of your ancestors: the Crownbearer must carry the relic to the "
            "crypt, or the throne will never open."
        ),
    },
    "garden": {
        "title": "Side Chapter: Moonlit Conservatory",
        "text": (
            "Silver petals drift beneath moonlit glass. Sister Elara tends "
            "the sacred grove, waiting for a hero to quiet the Moonlight Weaver."
        ),
    },
    "crypt": {
        "title": "Chapter VII: The King's Crypt",
        "text": (
            "The Bone Knight has guarded the royal passage for generations. "
            "The relic glows in your hand, and both the sealed throne door "
            "and a hidden vault stair beneath the crypt begin to stir."
        ),
    },
    "vault": {
        "title": "Secret Chapter: The Sunken Treasury",
        "text": (
            "Behind the Bone Knight's post lies Asteria's sunken treasury. "
            "Gold spills across the stone floor—but one gilded chest breathes "
            "with greedy life."
        ),
    },
    "throne": {
        "title": "Chapter VIII: The Ashen Throne",
        "text": (
            "The Ash Wyrm coils around the throne. It is the final guardian "
            "of the crown key. Defeat it, claim the key, and descend into "
            "the sanctum where the Crown Keeper waits."
        ),
    },
    "sanctum": {
        "title": "Final Chapter: The Crown Sanctum",
        "text": (
            "The Crown Keeper has watched over the Shattered Crown since the "
            "kingdom fell. It offers one final challenge. Defeat it and "
            "restore the crown, or let Asteria remain lost forever."
        ),
    },
    "camp": {
        "title": "Side Chapter: The Smugglers' Camp",
        "text": (
            "Beyond the Blighted Hollow, lanterns mark a camp of deserters. "
            "Smuggler Mira waves you over, but a Bandit Brute guards the loot. "
            "Cutthroats fear no crown, only a stronger blade."
        ),
    },
    "barrows": {
        "title": "Side Chapter: The Forgotten Barrows",
        "text": (
            "North of the Shrine, old burial mounds open to the sky. Seer Orin "
            "waits among the stones. The Barrow Wight inside has woken, and its "
            "Grave Chill saps the strength of the living."
        ),
    },
    "caverns": {
        "title": "Side Chapter: The Glacier Caverns",
        "text": (
            "East of the Conservatory, blue ice swallows every sound. A Frost "
            "Revenant guards a blade of living ice, the Glacier Edge. Its cold "
            "bites harder than any blade."
        ),
    },
    "depths": {
        "title": "Side Chapter: The Molten Depths",
        "text": (
            "Below the Forge, rivers of fire coil around an ancient serpent. "
            "The Magma Serpent is a true boss: its Pyroclasm burns through armor "
            "and its rage doubles the danger. Bring frost, shield, and courage."
        ),
    },
}
