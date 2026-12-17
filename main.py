import copy
import json
import math
import os
import random

import pygame

from audio import SoundEngine
from game_data import (
    ACCESSORIES,
    ACHIEVEMENTS,
    CLASSES,
    CONSUMABLES,
    DIFFICULTIES,
    ENEMIES,
    HEIGHT,
    PLAY_BOTTOM,
    PLAY_TOP,
    PLAYER_SPEED,
    ROOM_ITEMS,
    ROOMS,
    SHOP_STOCK,
    SIDE_QUESTS,
    SKILL_ORDER,
    SKILLS,
    STORY,
    WEAPONS,
    WIDTH,
    scale_point,
    scale_rect,
)
from sprites import (
    build_room_surface,
    draw_courtyard_fountain_water,
    draw_door_portal,
    draw_enemy_sprite,
    draw_hero,
    draw_item_sprite,
    draw_skill_icon,
    draw_torches,
)

SAVE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "savegame.json")


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("The Lost Vault: Crownbearer")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 28)
        self.small_font = pygame.font.Font(None, 22)
        self.tiny_font = pygame.font.Font(None, 18)
        self.title_font = pygame.font.Font(None, 56)
        self.large_font = pygame.font.Font(None, 84)

        self.sound = SoundEngine()
        self.room_surfaces = {
            rid: build_room_surface(rid, rdata) for rid, rdata in ROOMS.items()
        }
        self.button_rects = {}
        self.selected_skill_inspect = "power_strike"
        self.selected_class = "vanguard"
        self.selected_difficulty = "heroic"
        self.bestiary_index = 0
        self.journal_tab = "lore"
        self.reset()

    def reset(self, class_id="vanguard", difficulty="heroic"):
        self.selected_class = class_id if class_id in CLASSES else "vanguard"
        self.selected_difficulty = difficulty if difficulty in DIFFICULTIES else "heroic"
        cls = CLASSES[self.selected_class]

        self.player_rect = pygame.Rect(640, 506, 48, 52)
        self.player_position = pygame.Vector2(self.player_rect.topleft)
        self.player_facing = "down"
        self.player_moving = False
        self.walk_cycle = 0.0
        self.step_timer = 0.0
        self.animation_time = 0.0
        self.transition_cooldown = 0.0
        self.room_fade = 0.0
        self.screen_shake = 0.0

        self.dash_timer = 0.0
        self.dash_cooldown = 0.0
        self.dash_dir = pygame.Vector2(0, 1)
        self.afterimages = []

        skills = {skill: 0 for skill in SKILL_ORDER}
        skills[cls["starting_skill"]] = 1

        self.player = {
            "class_id": self.selected_class,
            "difficulty": self.selected_difficulty,
            "health": cls["health"],
            "max_health": cls["health"],
            "focus": cls["focus"],
            "max_focus": cls["focus"],
            "attack": cls["attack"],
            "level": 1,
            "experience": 0,
            "experience_to_next": 30,
            "skill_points": 2,
            "skills": skills,
            "gold": cls["gold"],
            "potions": cls["potions"],
            "consumables": {
                **{cid: 0 for cid in CONSUMABLES},
                "potion": cls["potions"],
                "tonic": 1,
            },
            "inventory": [],
            "owned_weapons": ["rusty_blade"],
            "weapon": copy.deepcopy(WEAPONS["rusty_blade"]),
            "bonus_crit": 0.0,
            "accessory": None,
            "owned_accessories": [],
            "completed_quests": [],
        }

        self.door_lock = True
        self.door_grace = 0.0
        self.door_check_pending = False
        self.door_prev_room = None
        self.current_room = "entrance"
        self.visited_rooms = {"entrance"}
        self.seen_stories = set()
        self.discovered_lore = []
        self.room_items = copy.deepcopy(ROOM_ITEMS)
        self.defeated_enemies = set()
        self.encountered_enemies = set()
        self.fountain_used_rooms = set()
        self.unlocked_achievements = []
        self.toasts = []

        self.stats = {
            "play_time": 0.0,
            "damage_dealt": 0,
            "crits": 0,
            "turns": 0,
            "skills_cast": 0,
            "chests_opened": 0,
            "crates_smashed": 0,
            "gold_earned": 0,
        }

        self.battle = None
        self.story_panel = None
        self.show_full_map = False
        self.state = "title"
        self.running = True
        self.message = "The kingdom awaits your first step. Talk to Merchant Vance [E] or head north!"
        self.floating_world_texts = []
        self.world_particles = []
        self.victory_confetti = []
        self.ambient_particles = [
            {
                "x": random.randrange(WIDTH),
                "y": random.randrange(PLAY_TOP, PLAY_BOTTOM),
                "speed": random.uniform(8, 22),
                "drift": random.uniform(-10, 10),
                "size": random.choice((1, 1, 2, 3)),
                "phase": random.uniform(0, math.tau),
            }
            for _ in range(75)
        ]
        self.walk_dust = []
        self.sound.play_music("title")

    def has_save(self):
        return os.path.exists(SAVE_PATH)

    def save_game(self):
        self.player["potions"] = self.player["consumables"].get("potion", 0)
        data = {
            "player": self.player,
            "current_room": self.current_room,
            "player_pos": [self.player_rect.x, self.player_rect.y],
            "visited_rooms": list(self.visited_rooms),
            "seen_stories": list(self.seen_stories),
            "discovered_lore": self.discovered_lore,
            "defeated_enemies": list(self.defeated_enemies),
            "encountered_enemies": list(self.encountered_enemies),
            "fountain_used_rooms": list(self.fountain_used_rooms),
            "unlocked_achievements": self.unlocked_achievements,
            "stats": self.stats,
            "room_items": {
                rid: [
                    {
                        "name": it["name"],
                        "kind": it["kind"],
                        "rect": [it["rect"].x, it["rect"].y, it["rect"].width, it["rect"].height],
                        "color": list(it["color"]),
                        **{k: v for k, v in it.items() if k not in ("name", "kind", "rect", "color")},
                    }
                    for it in items
                ]
                for rid, items in self.room_items.items()
            },
        }
        try:
            with open(SAVE_PATH, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except OSError:
            pass

    def load_game(self):
        if not self.has_save():
            return False
        try:
            with open(SAVE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            p = data["player"]
            self.reset(p.get("class_id", "vanguard"), p.get("difficulty", "heroic"))
            # Backward-safe defaults for older saves
            p.setdefault("gold", 25)
            p.setdefault("consumables", {"potion": p.get("potions", 2), "tonic": 1, "firebomb": 0, "iron_scroll": 0})
            for cid in CONSUMABLES:
                p["consumables"].setdefault(cid, 0)
            p.setdefault("class_id", "vanguard")
            p.setdefault("difficulty", "heroic")
            p.setdefault("bonus_crit", 0.0)
            p.setdefault("accessory", None)
            p.setdefault("owned_accessories", [])
            p.setdefault("completed_quests", [])
            p.setdefault("owned_weapons", ["rusty_blade"])
            p.setdefault("inventory", [])
            p.setdefault("skills", {skill: 0 for skill in SKILL_ORDER})
            for skill in SKILL_ORDER:
                p["skills"].setdefault(skill, 0)
            p.setdefault("weapon", copy.deepcopy(WEAPONS["rusty_blade"]))
            self.player = p
            self.current_room = data["current_room"]
            px, py = data["player_pos"]
            self.player_rect.topleft = (px, py)
            self.player_position.update(px, py)
            self.visited_rooms = set(data["visited_rooms"])
            self.seen_stories = set(data["seen_stories"])
            self.discovered_lore = data.get("discovered_lore", [])
            self.defeated_enemies = set(data["defeated_enemies"])
            self.encountered_enemies = set(data.get("encountered_enemies", list(self.defeated_enemies)))
            self.fountain_used_rooms = set(data.get("fountain_used_rooms", []))
            self.unlocked_achievements = data.get("unlocked_achievements", [])
            for k, v in data.get("stats", {}).items():
                self.stats[k] = v
            loaded_items = {}
            for rid, items in data["room_items"].items():
                loaded_items[rid] = []
                for it in items:
                    obj = dict(it)
                    obj["rect"] = pygame.Rect(*it["rect"])
                    obj["color"] = tuple(it["color"])
                    loaded_items[rid].append(obj)
            # New rooms added after an older save keep their default items
            for rid, items in ROOM_ITEMS.items():
                if rid not in loaded_items:
                    loaded_items[rid] = copy.deepcopy(items)
            self.room_items = loaded_items
            self.door_lock = True
            self.door_grace = 0.0
            self.door_check_pending = False
            self.door_prev_room = None
            self.state = "playing"
            self.message = f"Welcome back to {ROOMS[self.current_room]['name']}."
            self.sound.play_music("explore")
            return True
        except (OSError, KeyError, TypeError, ValueError):
            return False

    def start_game(self, class_id=None, difficulty=None):
        self.reset(class_id or self.selected_class, difficulty or self.selected_difficulty)
        self.state = "story"
        self.story_panel = STORY["prologue"]
        self.seen_stories.add("prologue")
        self.sound.play("ui_select")
        self.sound.play_music("explore")

    def unlock_achievement(self, ach_id):
        if ach_id in self.unlocked_achievements:
            return
        ach = next((a for a in ACHIEVEMENTS if a["id"] == ach_id), None)
        if not ach:
            return
        self.unlocked_achievements.append(ach_id)
        self.sound.play("toast")
        self.toasts.append(
            {"title": f"Achievement: {ach['name']}", "desc": ach["desc"], "life": 3.6, "max_life": 3.6}
        )

    def run(self):
        while self.running:
            dt = min(0.05, self.clock.tick(60) / 1000.0)

            for event in pygame.event.get():
                self.handle_event(event)

            self.animation_time += dt
            self.screen_shake = max(0.0, self.screen_shake - dt * 28.0)
            self.room_fade = max(0.0, self.room_fade - dt * 2.8)

            if self.state in ("playing", "story", "ability_tree", "inventory", "status", "journal", "shop", "bestiary", "battle"):
                self.stats["play_time"] += dt

            if self.state == "playing":
                self.update_movement(dt)
            elif self.state == "battle":
                self.update_battle(dt)
            elif self.state == "won":
                self._update_victory_confetti(dt)

            self._update_world_texts(dt)
            self._update_world_particles(dt)
            self.toasts = [t for t in self.toasts if self._decay_particle(t, dt)]
            self.draw()

        pygame.quit()

    def _update_world_texts(self, dt):
        active = []
        for ft in self.floating_world_texts:
            ft["life"] -= dt
            ft["y"] -= 26 * dt
            if ft["life"] > 0:
                active.append(ft)
        self.floating_world_texts = active

    def _update_world_particles(self, dt):
        active = []
        for p in self.world_particles:
            p["life"] -= dt
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] += 180 * dt
            if p["life"] > 0:
                active.append(p)
        self.world_particles = active

    def _update_victory_confetti(self, dt):
        if len(self.victory_confetti) < 70:
            self.victory_confetti.append(
                {
                    "x": random.randrange(WIDTH),
                    "y": random.randint(-40, 0),
                    "vx": random.uniform(-35, 35),
                    "vy": random.uniform(60, 130),
                    "color": random.choice([(255, 215, 85), (120, 215, 255), (245, 115, 145), (130, 235, 165)]),
                    "size": random.randint(4, 8),
                }
            )
        for c in self.victory_confetti:
            c["x"] = (c["x"] + c["vx"] * dt) % WIDTH
            c["y"] += c["vy"] * dt
            if c["y"] > HEIGHT:
                c["y"] = -10
                c["x"] = random.randrange(WIDTH)

    def spawn_world_text(self, text, x, y, color=(255, 235, 140)):
        self.floating_world_texts.append(
            {"text": text, "x": x, "y": y, "color": color, "life": 1.4, "max_life": 1.4}
        )

    def spawn_world_burst(self, x, y, color, count=14):
        for _ in range(count):
            ang = random.uniform(0, math.tau)
            spd = random.uniform(40, 175)
            self.world_particles.append(
                {
                    "x": float(x),
                    "y": float(y),
                    "vx": math.cos(ang) * spd,
                    "vy": math.sin(ang) * spd - 45,
                    "color": color,
                    "size": random.randint(3, 6),
                    "life": random.uniform(0.35, 0.7),
                    "max_life": 0.7,
                }
            )

    def handle_event(self, event):
        if event.type == pygame.QUIT:
            self.running = False
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.handle_click(event.pos)
            return

        if event.type != pygame.KEYDOWN:
            return

        if event.key == pygame.K_m:
            muted = self.sound.toggle_mute()
            self.message = "Audio muted." if muted else "Audio enabled."
            return

        if self.state == "title":
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                if self.has_save():
                    if not self.load_game():
                        self.state = "class_select"
                    else:
                        self.sound.play("ui_select")
                else:
                    self.sound.play("ui_select")
                    self.state = "class_select"
            elif event.key == pygame.K_n:
                self.sound.play("ui_select")
                self.state = "class_select"
            elif event.key == pygame.K_ESCAPE:
                self.running = False

        elif self.state == "class_select":
            if event.key == pygame.K_ESCAPE:
                self.state = "title"
            elif event.key == pygame.K_1:
                self.selected_class = "vanguard"
                self.sound.play("ui_move")
            elif event.key == pygame.K_2:
                self.selected_class = "arcanist"
                self.sound.play("ui_move")
            elif event.key == pygame.K_3:
                self.selected_class = "shadowblade"
                self.sound.play("ui_move")
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.start_game(self.selected_class, self.selected_difficulty)

        elif self.state == "story":
            if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                self.sound.play("ui_select")
                self.state = "playing"
                if "entrance" not in self.seen_stories and self.current_room == "entrance":
                    self.seen_stories.add("entrance")
                    self.story_panel = STORY["entrance"]
                    self.state = "story"

        elif self.state == "playing":
            if event.key == pygame.K_ESCAPE:
                if self.show_full_map:
                    self.show_full_map = False
                else:
                    self.sound.play("ui_move")
                    self.state = "pause"
            elif event.key == pygame.K_TAB:
                self.show_full_map = not self.show_full_map
                self.sound.play("ui_move")
            elif event.key in (pygame.K_SPACE, pygame.K_LSHIFT):
                self.trigger_dash()
            elif event.key == pygame.K_e:
                self.interact()
            elif event.key == pygame.K_k:
                self.sound.play("ui_move")
                self.state = "ability_tree"
            elif event.key == pygame.K_i:
                self.sound.play("ui_move")
                self.state = "inventory"
            elif event.key == pygame.K_c:
                self.sound.play("ui_move")
                self.state = "status"
            elif event.key == pygame.K_j:
                self.sound.play("ui_move")
                self.state = "journal"
            elif event.key == pygame.K_v:
                self.sound.play("ui_move")
                self.state = "bestiary"
            elif event.key == pygame.K_q:
                self.use_overworld_consumable("potion")
            elif event.key == pygame.K_g:
                self.cycle_accessory()

        elif self.state == "pause":
            if event.key == pygame.K_ESCAPE:
                self.sound.play("ui_move")
                self.state = "playing"

        elif self.state == "shop":
            if event.key == pygame.K_ESCAPE:
                self.sound.play("ui_move")
                self.state = "playing"
            elif event.key in (pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9, pygame.K_0):
                key_map = {pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2, pygame.K_4: 3, pygame.K_5: 4,
                           pygame.K_6: 5, pygame.K_7: 6, pygame.K_8: 7, pygame.K_9: 8, pygame.K_0: 9}
                idx = key_map[event.key]
                if idx < len(SHOP_STOCK):
                    self.buy_shop_item(SHOP_STOCK[idx])

        elif self.state == "bestiary":
            keys = list(ENEMIES.keys())
            if event.key in (pygame.K_v, pygame.K_ESCAPE):
                self.sound.play("ui_move")
                self.state = "playing"
            elif event.key in (pygame.K_RIGHT, pygame.K_d, pygame.K_DOWN, pygame.K_s):
                self.bestiary_index = (self.bestiary_index + 1) % len(keys)
                self.sound.play("ui_move")
            elif event.key in (pygame.K_LEFT, pygame.K_a, pygame.K_UP, pygame.K_w):
                self.bestiary_index = (self.bestiary_index - 1) % len(keys)
                self.sound.play("ui_move")

        elif self.state == "ability_tree":
            if event.key in (pygame.K_k, pygame.K_ESCAPE):
                self.sound.play("ui_move")
                self.state = "playing"
            elif pygame.K_1 <= event.key <= pygame.K_8:
                idx = event.key - pygame.K_1
                if idx < len(SKILL_ORDER):
                    skill = SKILL_ORDER[idx]
                    self.selected_skill_inspect = skill
                    self.upgrade_skill(skill)

        elif self.state == "inventory":
            if event.key in (pygame.K_i, pygame.K_ESCAPE):
                self.sound.play("ui_move")
                self.state = "playing"
            elif event.key == pygame.K_u:
                self.use_overworld_consumable("potion")
            elif event.key == pygame.K_t:
                self.use_overworld_consumable("tonic")
            elif event.key == pygame.K_g:
                self.cycle_accessory()
            elif pygame.K_1 <= event.key <= pygame.K_9:
                idx = event.key - pygame.K_1
                if idx < len(self.player["owned_weapons"]):
                    self.equip_weapon(self.player["owned_weapons"][idx])

        elif self.state == "status":
            if event.key in (pygame.K_c, pygame.K_ESCAPE):
                self.sound.play("ui_move")
                self.state = "playing"

        elif self.state == "journal":
            if event.key in (pygame.K_j, pygame.K_ESCAPE):
                self.sound.play("ui_move")
                self.state = "playing"
            elif event.key == pygame.K_TAB:
                self.journal_tab = "achievements" if self.journal_tab == "lore" else "lore"
                self.sound.play("ui_move")

        elif self.state == "battle":
            self.handle_battle_event(event.key)

        elif self.state in ("game_over", "won"):
            if event.key == pygame.K_r:
                self.sound.play("ui_select")
                self.state = "class_select"
            elif event.key == pygame.K_ESCAPE:
                self.running = False

    def handle_click(self, pos):
        for tag, rect in list(self.button_rects.items()):
            if not rect.collidepoint(pos):
                continue

            if tag == "mute":
                muted = self.sound.toggle_mute()
                self.message = "Audio muted." if muted else "Audio enabled."
                return

            if self.state == "title":
                if tag == "continue" and self.has_save():
                    self.sound.play("ui_select")
                    if not self.load_game():
                        self.state = "class_select"
                elif tag == "new_game":
                    self.sound.play("ui_select")
                    self.state = "class_select"
                return

            if self.state == "class_select":
                if tag.startswith("pick_class:"):
                    self.selected_class = tag.split(":", 1)[1]
                    self.sound.play("ui_move")
                elif tag.startswith("pick_diff:"):
                    self.selected_difficulty = tag.split(":", 1)[1]
                    self.sound.play("ui_move")
                elif tag == "embark":
                    self.start_game(self.selected_class, self.selected_difficulty)
                elif tag == "back_title":
                    self.state = "title"
                return

            if self.state == "story" and tag == "story_continue":
                self.sound.play("ui_select")
                self.state = "playing"
                if "entrance" not in self.seen_stories and self.current_room == "entrance":
                    self.seen_stories.add("entrance")
                    self.story_panel = STORY["entrance"]
                    self.state = "story"
                return

            if self.state == "playing":
                if tag == "hud_skills":
                    self.sound.play("ui_move")
                    self.state = "ability_tree"
                elif tag == "hud_inv":
                    self.sound.play("ui_move")
                    self.state = "inventory"
                elif tag == "hud_status":
                    self.sound.play("ui_move")
                    self.state = "status"
                elif tag == "hud_journal":
                    self.sound.play("ui_move")
                    self.state = "journal"
                elif tag == "hud_bestiary":
                    self.sound.play("ui_move")
                    self.state = "bestiary"
                elif tag == "hud_map":
                    self.sound.play("ui_move")
                    self.show_full_map = not self.show_full_map
                return

            if self.state == "pause":
                if tag == "pause_resume":
                    self.state = "playing"
                elif tag == "pause_save":
                    self.save_game()
                    self.sound.play("pickup")
                    self.message = "Journey saved!"
                    self.state = "playing"
                elif tag == "pause_bestiary":
                    self.state = "bestiary"
                elif tag == "pause_journal":
                    self.state = "journal"
                elif tag == "pause_music":
                    self.sound.toggle_music()
                elif tag == "pause_title":
                    self.save_game()
                    self.state = "title"
                    self.sound.play_music("title")
                elif tag == "pause_quit":
                    self.save_game()
                    self.running = False
                return

            if self.state == "shop":
                if tag == "close_modal":
                    self.state = "playing"
                elif tag.startswith("shop_buy:"):
                    idx = int(tag.split(":", 1)[1])
                    if idx < len(SHOP_STOCK):
                        self.buy_shop_item(SHOP_STOCK[idx])
                return

            if self.state == "bestiary":
                if tag == "close_modal":
                    self.state = "playing"
                elif tag.startswith("bestiary_pick:"):
                    self.bestiary_index = int(tag.split(":", 1)[1])
                    self.sound.play("ui_move")
                return

            if self.state == "ability_tree":
                if tag == "close_modal":
                    self.sound.play("ui_move")
                    self.state = "playing"
                elif tag.startswith("skill_node:"):
                    sid = tag.split(":", 1)[1]
                    self.selected_skill_inspect = sid
                    self.upgrade_skill(sid)
                return

            if self.state == "inventory":
                if tag == "close_modal":
                    self.sound.play("ui_move")
                    self.state = "playing"
                elif tag == "use_potion":
                    self.use_overworld_consumable("potion")
                elif tag == "use_tonic":
                    self.use_overworld_consumable("tonic")
                elif tag.startswith("equip_weapon:"):
                    self.equip_weapon(tag.split(":", 1)[1])
                elif tag.startswith("equip_acc:"):
                    self.equip_accessory(tag.split(":", 1)[1])
                return

            if self.state == "journal":
                if tag == "close_modal":
                    self.state = "playing"
                elif tag == "tab_lore":
                    self.journal_tab = "lore"
                elif tag == "tab_ach":
                    self.journal_tab = "achievements"
                return

            if self.state == "status" and tag == "close_modal":
                self.sound.play("ui_move")
                self.state = "playing"
                return

            if self.state == "battle" and self.battle and self.battle["anim_state"] == "menu":
                if tag == "battle_attack":
                    self.perform_battle_action("attack")
                elif tag == "battle_skill":
                    self.open_battle_skills()
                elif tag == "battle_defend":
                    self.perform_battle_action("defend")
                elif tag == "battle_items":
                    self.open_battle_items()
                elif tag == "battle_crownburst":
                    self.use_crownburst()
                elif tag == "battle_back":
                    self.battle["phase"] = "menu"
                    self.battle["message"] = "Choose your next move."
                    self.sound.play("ui_move")
                elif tag.startswith("battle_use_skill:"):
                    self.use_skill(tag.split(":", 1)[1])
                elif tag.startswith("battle_use_item:"):
                    self.use_battle_consumable(tag.split(":", 1)[1])
                return

            if self.state in ("game_over", "won") and tag == "restart":
                self.sound.play("ui_select")
                self.state = "class_select"
                return

    def buy_shop_item(self, entry):
        if self.player["gold"] < entry["price"]:
            self.sound.play("door_locked")
            self.message = f"Not enough Gold! Need {entry['price']}g."
            return
        self.player["gold"] -= entry["price"]
        if entry["kind"] == "consumable":
            cid = entry["id"]
            self.player["consumables"][cid] = self.player["consumables"].get(cid, 0) + 1
            self.player["potions"] = self.player["consumables"].get("potion", 0)
        elif entry["id"] == "upgrade_atk":
            self.player["attack"] += 2
        elif entry["id"] == "upgrade_hp":
            self.player["max_health"] += 15
            self.player["health"] = min(self.player["max_health"], self.player["health"] + 15)
        elif entry["id"] == "upgrade_focus":
            self.player["max_focus"] += 20
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 20)
        elif entry["id"] == "upgrade_crit":
            self.player["bonus_crit"] = self.player.get("bonus_crit", 0.0) + 0.05
        self.sound.play("shop_buy")
        self.message = f"Purchased {entry['name']} for {entry['price']}g!"
        self.save_game()

    def equip_weapon(self, wid):
        if wid not in self.player["owned_weapons"]:
            return
        self.player["weapon"] = copy.deepcopy(WEAPONS[wid])
        self.sound.play("pickup")
        self.message = f"Equipped {self.player['weapon']['name']} (+{self.player['weapon']['damage']} ATK)."

    def crit_chance(self):
        acc = ACCESSORIES.get(self.player.get("accessory") or "")
        return (
            self.player["weapon"].get("crit_bonus", 0.05)
            + (0.04 if self.player["level"] >= 3 else 0.0)
            + (0.12 if self.player["class_id"] == "shadowblade" else 0.0)
            + self.player.get("bonus_crit", 0.0)
            + (acc["bonus_crit"] if acc else 0.0)
        )

    def _apply_accessory_bonus(self, acc, sign):
        self.player["max_health"] += sign * acc["bonus_hp"]
        self.player["max_focus"] += sign * acc["bonus_focus"]
        self.player["attack"] += sign * acc["bonus_atk"]
        if sign > 0:
            self.player["health"] = min(self.player["max_health"], self.player["health"] + acc["bonus_hp"])
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + acc["bonus_focus"])
        else:
            self.player["health"] = min(self.player["health"], self.player["max_health"])
            self.player["focus"] = min(self.player["focus"], self.player["max_focus"])

    def equip_accessory(self, aid, save=True):
        if aid not in self.player["owned_accessories"] or aid not in ACCESSORIES:
            return
        old_id = self.player.get("accessory")
        if old_id == aid:
            self.message = f"{ACCESSORIES[aid]['name']} is already equipped."
            return
        if old_id in ACCESSORIES:
            self._apply_accessory_bonus(ACCESSORIES[old_id], -1)
        acc = ACCESSORIES[aid]
        self._apply_accessory_bonus(acc, 1)
        self.player["accessory"] = aid
        self.sound.play("pickup")
        self.spawn_world_text(acc["name"], self.player_rect.centerx, self.player_rect.top, acc["color"])
        self.message = f"Equipped {acc['name']}: {acc['perk']}."
        self.unlock_achievement("accessorized")
        if save:
            self.save_game()

    def cycle_accessory(self):
        owned = self.player.get("owned_accessories", [])
        if not owned:
            self.message = "You have no accessories yet."
            return
        cur = self.player.get("accessory")
        try:
            idx = (owned.index(cur) + 1) % len(owned)
        except ValueError:
            idx = 0
        self.equip_accessory(owned[idx])

    def use_overworld_consumable(self, cid):
        count = self.player["consumables"].get(cid, 0)
        if count <= 0:
            self.message = f"You have no {CONSUMABLES[cid]['name']}s left."
            self.sound.play("door_locked")
            return
        if cid == "potion":
            if self.player["health"] >= self.player["max_health"] and self.player["focus"] >= self.player["max_focus"]:
                self.message = "Your health and focus are already full."
                return
            self.player["consumables"]["potion"] -= 1
            self.player["potions"] = self.player["consumables"]["potion"]
            self.player["health"] = min(self.player["max_health"], self.player["health"] + 28)
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 10)
            self.sound.play("heal")
            self.spawn_world_text("+28 HP", self.player_rect.centerx, self.player_rect.top, (110, 240, 145))
            self.message = f"Used Health Potion. HP: {self.player['health']}/{self.player['max_health']}."
        elif cid == "tonic":
            if self.player["focus"] >= self.player["max_focus"]:
                self.message = "Your Focus is already full."
                return
            self.player["consumables"]["tonic"] -= 1
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 35)
            self.sound.play("heal")
            self.spawn_world_text("+35 MP", self.player_rect.centerx, self.player_rect.top, (110, 195, 255))
            self.message = f"Used Focus Tonic. Focus: {self.player['focus']}/{self.player['max_focus']}."

    def trigger_dash(self):
        if self.dash_cooldown > 0 or self.dash_timer > 0 or self.show_full_map:
            return
        keys = pygame.key.get_pressed()
        dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
        dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])
        if dx == 0 and dy == 0:
            facing_map = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
            dx, dy = facing_map[self.player_facing]
        vec = pygame.Vector2(dx, dy)
        if vec.length_squared() > 0:
            vec = vec.normalize()
        self.dash_dir = vec
        self.dash_timer = 0.16
        self.dash_cooldown = 0.48 if self.player["class_id"] == "shadowblade" else 0.75
        self.sound.play("dash")

    def update_movement(self, dt):
        self.transition_cooldown = max(0.0, self.transition_cooldown - dt)
        self.dash_cooldown = max(0.0, self.dash_cooldown - dt)

        if self.door_grace > 0:
            self.door_grace = max(0.0, self.door_grace - dt)
        elif self.door_check_pending and self.transition_cooldown <= 0:
            if self._attempt_door_detection():
                return

        if self.dash_timer > 0:
            self.dash_timer = max(0.0, self.dash_timer - dt)
            move_vec = self.dash_dir * (PLAYER_SPEED * 2.75)
            self.player_moving = True
            self.afterimages.append(
                {
                    "x": self.player_rect.centerx,
                    "y": self.player_rect.bottom,
                    "facing": self.player_facing,
                    "life": 0.22,
                }
            )
            # Dashing through crates smashes them!
            for item in list(self.room_items.get(self.current_room, [])):
                if item["kind"] == "crate" and self.player_rect.inflate(16, 16).colliderect(scale_rect(item["rect"])):
                    self._smash_crate(item)
        else:
            keys = pygame.key.get_pressed()
            dx = (keys[pygame.K_d] or keys[pygame.K_RIGHT]) - (keys[pygame.K_a] or keys[pygame.K_LEFT])
            dy = (keys[pygame.K_s] or keys[pygame.K_DOWN]) - (keys[pygame.K_w] or keys[pygame.K_UP])

            if dx and dy:
                inv = 1.0 / math.sqrt(2)
                dx *= inv
                dy *= inv

            self.player_moving = bool(dx or dy)
            if self.player_moving:
                if abs(dx) >= abs(dy):
                    self.player_facing = "right" if dx > 0 else "left"
                else:
                    self.player_facing = "down" if dy > 0 else "up"

                self.walk_cycle += dt * 11.5
                self.step_timer += dt
                if self.step_timer >= 0.28:
                    self.step_timer = 0.0
                    self.sound.play("step")
                if random.random() < dt * 14:
                    self.walk_dust.append(
                        {"x": self.player_rect.centerx + random.randint(-12, 12), "y": self.player_rect.bottom, "life": 0.42}
                    )
            move_vec = pygame.Vector2(dx, dy) * PLAYER_SPEED

        obstacles = [scale_rect(r) for r in ROOMS[self.current_room].get("obstacles", [])]

        self.player_position.x += move_vec.x * dt
        self.player_rect.x = round(self.player_position.x)
        self.player_rect.left = max(24, min(self.player_rect.left, WIDTH - 72))
        for obs in obstacles:
            if self.player_rect.colliderect(obs):
                if move_vec.x > 0:
                    self.player_rect.right = obs.left
                elif move_vec.x < 0:
                    self.player_rect.left = obs.right
        self.player_position.x = float(self.player_rect.x)

        self.player_position.y += move_vec.y * dt
        self.player_rect.y = round(self.player_position.y)
        self.player_rect.top = max(PLAY_TOP + 16, min(self.player_rect.top, PLAY_BOTTOM - 68))
        for obs in obstacles:
            if self.player_rect.colliderect(obs):
                if move_vec.y > 0:
                    self.player_rect.bottom = obs.top
                elif move_vec.y < 0:
                    self.player_rect.top = obs.bottom
        self.player_position.y = float(self.player_rect.y)

        self.walk_dust = [p for p in self.walk_dust if self._decay_particle(p, dt)]
        self.afterimages = [p for p in self.afterimages if self._decay_particle(p, dt)]

        if self.try_room_transition():
            return

        if self.current_room in ENEMIES and self.current_room not in self.defeated_enemies:
            enemy = ENEMIES[self.current_room]
            if self.player_rect.colliderect(scale_rect(enemy["rect"])):
                self.start_battle(enemy)

    def _decay_particle(self, p, dt):
        p["life"] -= dt
        return p["life"] > 0

    def try_room_transition(self):
        room = ROOMS[self.current_room]
        # Latch: after arriving, the player must step clear of every door before
        # another door can trigger. This stops doors from bouncing you back.
        if self.door_lock:
            if any(self.player_rect.colliderect(scale_rect(d["rect"])) for d in room["doors"]):
                return False
            self.door_lock = False
        if self.transition_cooldown > 0:
            return False
        for door in room["doors"]:
            if not self.player_rect.colliderect(scale_rect(door["rect"])):
                continue

            req_enemy = door.get("requires_enemy")
            if req_enemy and req_enemy not in self.defeated_enemies:
                self.sound.play("door_locked")
                self.transition_cooldown = 0.45
                ename = ENEMIES[req_enemy]["name"]
                self.message = f"The {door['label']} passage is sealed while the {ename} still stands!"
                self.spawn_world_text(f"Defeat {ename}", self.player_rect.centerx, self.player_rect.top - 10, (255, 110, 110))
                return False

            required = door["requires"]
            if required and required not in self.player["inventory"]:
                self.sound.play("door_locked")
                self.transition_cooldown = 0.45
                req_name = required.replace("_", " ").title()
                self.message = f"The {door['label']} door is sealed. You need the {req_name}."
                self.spawn_world_text(f"Needs {req_name}", self.player_rect.centerx, self.player_rect.top - 10, (255, 110, 110))
                return False

            destination = door["destination"]
            prev_room = self.current_room
            self.current_room = destination
            self.visited_rooms.add(destination)
            self.player_rect.topleft = scale_point(door["spawn"])
            self.player_position.update(self.player_rect.topleft)
            self.transition_cooldown = 0.38
            self.door_lock = True
            self.door_prev_room = prev_room
            self.door_grace = 1.0
            self.door_check_pending = destination != "entrance"
            self.room_fade = 1.0
            self.walk_dust.clear()
            self.afterimages.clear()
            self.sound.play("door_open")
            self.message = ROOMS[destination]["description"]

            if destination == "vault":
                self.unlock_achievement("vault_raider")

            if destination in STORY and destination not in self.seen_stories:
                self.seen_stories.add(destination)
                self.story_panel = STORY[destination]
                self.state = "story"
            self.save_game()
            return True

        return False

    def _attempt_door_detection(self):
        self.door_check_pending = False
        room = ROOMS[self.current_room]
        if any(self.player_rect.colliderect(scale_rect(d["rect"])) for d in room["doors"]):
            self.door_check_pending = True
            return False
        diff = DIFFICULTIES.get(self.player.get("difficulty", "heroic"), DIFFICULTIES["heroic"])
        chance = diff.get("door_detect", 0.18)
        if self.current_room in ENEMIES and self.current_room not in self.defeated_enemies:
            chance += 0.07
        if random.random() >= chance:
            return False
        back = self.door_prev_room
        self.door_prev_room = None
        if not back or back not in ROOMS:
            return False
        sent_room = self.current_room
        # A door's "spawn" is the landing point in its destination room.
        # Find the door in this room that leads back, so we land near it.
        spawn = None
        for d in ROOMS[sent_room]["doors"]:
            if d["destination"] == back:
                spawn = d["spawn"]
                break
        if spawn is None:
            for rdata in ROOMS.values():
                for d in rdata["doors"]:
                    if d["destination"] == back:
                        spawn = d["spawn"]
                        break
                if spawn is not None:
                    break
        if spawn is None:
            spawn = (456, 425)
        self.current_room = back
        self.player_rect.topleft = scale_point(spawn)
        self.player_position.update(self.player_rect.topleft)
        self.transition_cooldown = 0.5
        self.door_lock = True
        self.door_grace = 0.0
        self.door_check_pending = False
        self.room_fade = 1.0
        self.walk_dust.clear()
        self.afterimages.clear()
        self.sound.play("door_locked")
        self.message = f"The door's ward senses you! Its magic hurls you back into {ROOMS[back]['name']}."
        self.spawn_world_text("Detected by the door!", self.player_rect.centerx, self.player_rect.top - 12, (255, 120, 90))
        self.toasts.append({
            "title": "Detected by the door!",
            "desc": f"Thrown back to {ROOMS[back]['name']}.",
            "life": 2.6,
            "max_life": 2.6,
        })
        self.save_game()
        return True

    def _nearest_interactable(self):
        items = self.room_items.get(self.current_room, [])
        for item in items:
            if self.player_rect.inflate(38, 38).colliderect(scale_rect(item["rect"])):
                return item
        return None

    def _grant_loot_bundle(self, loot_id, cx, cy):
        if loot_id == "gold_15":
            self.player["gold"] += 15
            self.stats["gold_earned"] += 15
            self.sound.play("coin")
            self.spawn_world_text("+15 Gold", cx, cy, (255, 220, 85))
            return "+15 Gold!"
        if loot_id == "gold_35":
            self.player["gold"] += 35
            self.stats["gold_earned"] += 35
            self.sound.play("coin")
            self.spawn_world_text("+35 Gold", cx, cy, (255, 220, 85))
            return "+35 Gold!"
        if loot_id == "tonic":
            self.player["consumables"]["tonic"] += 1
            self.sound.play("pickup")
            self.spawn_world_text("+1 Focus Tonic", cx, cy, (115, 200, 255))
            return "Found a Focus Tonic!"
        if loot_id == "firebomb":
            self.player["consumables"]["firebomb"] += 1
            self.sound.play("pickup")
            self.spawn_world_text("+1 Firebomb", cx, cy, (255, 145, 70))
            return "Found a Firebomb!"
        if loot_id == "iron_scroll":
            self.player["consumables"]["iron_scroll"] += 1
            self.sound.play("pickup")
            self.spawn_world_text("+1 Iron Scroll", cx, cy, (140, 235, 230))
            return "Found an Iron Ward Scroll!"
        if loot_id == "frost_flask":
            self.player["consumables"]["frost_flask"] += 1
            self.sound.play("pickup")
            self.spawn_world_text("+1 Frost Flask", cx, cy, (170, 225, 255))
            return "Found a Frost Flask!"
        if loot_id == "elixir":
            self.player["consumables"]["elixir"] += 1
            self.sound.play("pickup")
            self.spawn_world_text("+1 Elixir of Dawn", cx, cy, (255, 230, 150))
            return "Found an Elixir of Dawn!"
        if loot_id == "gold_30_potion":
            self.player["gold"] += 30
            self.stats["gold_earned"] += 30
            self.player["consumables"]["potion"] += 1
            self.player["potions"] = self.player["consumables"]["potion"]
            self.sound.play("chest")
            self.spawn_world_text("+30g & Potion", cx, cy, (255, 220, 95))
            return "Found +30 Gold and a Health Potion!"
        if loot_id == "gold_45_tonic":
            self.player["gold"] += 45
            self.stats["gold_earned"] += 45
            self.player["consumables"]["tonic"] += 1
            self.player["consumables"]["firebomb"] += 1
            self.sound.play("chest")
            self.spawn_world_text("+45g, Tonic & Bomb", cx, cy, (255, 220, 95))
            return "Found +45 Gold, Focus Tonic, and Firebomb!"
        if loot_id == "vault_jackpot":
            self.player["gold"] += 100
            self.stats["gold_earned"] += 100
            self.player["consumables"]["potion"] += 1
            self.player["potions"] = self.player["consumables"]["potion"]
            self.player["consumables"]["firebomb"] += 1
            self.player["consumables"]["iron_scroll"] += 1
            self.sound.play("chest")
            self.spawn_world_text("+100g & Royal Spoils!", cx, cy, (255, 225, 85))
            return "Treasury Jackpot! +100 Gold, Potion, Firebomb & Iron Ward Scroll!"
        if loot_id == "frost_chest":
            self.player["gold"] += 25
            self.stats["gold_earned"] += 25
            self.player["consumables"]["frost_flask"] += 2
            self.sound.play("chest")
            self.spawn_world_text("+25g & 2 Frost Flasks", cx, cy, (170, 225, 255))
            return "Found +25 Gold and 2 Frost Flasks!"
        if loot_id == "elixir_bundle":
            self.player["gold"] += 40
            self.stats["gold_earned"] += 40
            self.player["consumables"]["elixir"] += 1
            self.sound.play("chest")
            self.spawn_world_text("+40g & Elixir", cx, cy, (255, 225, 145))
            return "Found +40 Gold and an Elixir of Dawn!"
        if loot_id == "camp_chest":
            self.player["gold"] += 55
            self.stats["gold_earned"] += 55
            self.player["consumables"]["firebomb"] += 2
            self.sound.play("chest")
            self.spawn_world_text("+55g & 2 Firebombs", cx, cy, (255, 200, 110))
            return "Found +55 Gold and 2 Firebombs!"
        if loot_id == "barrow_chest":
            self.player["gold"] += 70
            self.stats["gold_earned"] += 70
            self.player["consumables"]["iron_scroll"] += 2
            self.player["consumables"]["potion"] += 1
            self.player["potions"] = self.player["consumables"]["potion"]
            self.sound.play("chest")
            self.spawn_world_text("+70g, 2 Scrolls & Potion", cx, cy, (220, 205, 255))
            return "Found +70 Gold, 2 Iron Ward Scrolls, and a Health Potion!"
        if loot_id == "cave_chest":
            self.player["gold"] += 85
            self.stats["gold_earned"] += 85
            self.player["consumables"]["elixir"] += 1
            self.player["consumables"]["frost_flask"] += 2
            self.sound.play("chest")
            self.spawn_world_text("+85g, Elixir & Flasks", cx, cy, (175, 230, 255))
            return "Found +85 Gold, an Elixir of Dawn, and 2 Frost Flasks!"
        if loot_id == "depths_chest":
            self.player["gold"] += 150
            self.stats["gold_earned"] += 150
            self.player["consumables"]["firebomb"] += 2
            self.player["consumables"]["iron_scroll"] += 2
            self.player["consumables"]["potion"] += 2
            self.player["potions"] = self.player["consumables"]["potion"]
            self.sound.play("chest")
            self.spawn_world_text("+150g & Royal Spoils", cx, cy, (255, 200, 100))
            return "Found +150 Gold, 2 Firebombs, 2 Iron Scrolls, and 2 Health Potions!"
        return ""

    def _smash_crate(self, item):
        if item in self.room_items.get(self.current_room, []):
            self.room_items[self.current_room].remove(item)
        r = scale_rect(item["rect"])
        self.sound.play("smash")
        self.spawn_world_burst(r.centerx, r.centery, item["color"], count=16)
        self.stats["crates_smashed"] += 1
        msg = self._grant_loot_bundle(item.get("loot", "gold_15"), r.centerx, r.top)
        self.message = f"Smashed {item['name']}! {msg}"
        if self.stats["crates_smashed"] >= 4:
            self.unlock_achievement("crate_smasher")
        self.save_game()

    def _talk_to_npc(self, item):
        qid = item.get("quest")
        self.sound.play("npc_talk")
        if not qid or qid not in SIDE_QUESTS:
            self.message = f"{item['name']} nods quietly."
            return
        quest = SIDE_QUESTS[qid]
        if qid in self.player.get("completed_quests", []):
            self.message = f"{item['name']}: \"Thank you again, Crownbearer. The realm remembers your deed.\""
            return
        if quest["target_enemy"] not in self.defeated_enemies:
            ename = ENEMIES[quest["target_enemy"]]["name"]
            self.message = f"{item['name']} - {quest['title']}: {quest['desc']} ({ename} still stands.)"
            self.spawn_world_text(f"Quest: {quest['title']}", self.player_rect.centerx, self.player_rect.top, (255, 220, 110))
            return
        self.player.setdefault("completed_quests", []).append(qid)
        rw = quest.get("rewards", {})
        gold = rw.get("gold", 0)
        self.player["gold"] += gold
        self.stats["gold_earned"] += gold
        if rw.get("skill_points"):
            self.player["skill_points"] += rw["skill_points"]
        for cid, cnt in rw.get("consumables", {}).items():
            self.player["consumables"][cid] = self.player["consumables"].get(cid, 0) + cnt
        self.player["potions"] = self.player["consumables"].get("potion", 0)
        if rw.get("max_health"):
            self.player["max_health"] += rw["max_health"]
            self.player["health"] = min(self.player["max_health"], self.player["health"] + rw["max_health"])
        if rw.get("weapon"):
            wid = rw["weapon"]
            if wid not in self.player["owned_weapons"]:
                self.player["owned_weapons"].append(wid)
            self.player["weapon"] = copy.deepcopy(WEAPONS[wid])
            if len(self.player["owned_weapons"]) >= len(WEAPONS):
                self.unlock_achievement("arsenal")
        if rw.get("accessory"):
            aid = rw["accessory"]
            if aid not in self.player["owned_accessories"]:
                self.player["owned_accessories"].append(aid)
            self.equip_accessory(aid, save=False)
        if rw.get("xp"):
            self.gain_experience(rw["xp"])
        self.sound.play("quest")
        self.spawn_world_burst(self.player_rect.centerx, self.player_rect.centery, (255, 220, 110), 22)
        self.spawn_world_text("Quest Complete!", self.player_rect.centerx, self.player_rect.top, (255, 225, 120))
        self.message = f"Quest complete: {quest['title']}! Reward: {quest['reward_text']}."
        done = len(self.player["completed_quests"])
        if done >= 2:
            self.unlock_achievement("quest_hero")
        if done >= len(SIDE_QUESTS):
            self.unlock_achievement("quest_master")
        self.save_game()

    def interact(self):
        item = self._nearest_interactable()
        if not item:
            self.message = "There is nothing nearby to inspect or collect."
            return

        required_enemy = item.get("requires_enemy")
        if required_enemy and required_enemy not in self.defeated_enemies:
            self.sound.play("door_locked")
            self.message = "The room's guardian must be defeated first!"
            self.spawn_world_text("Guarded!", self.player_rect.centerx, self.player_rect.top, (255, 120, 120))
            return

        kind = item["kind"]
        if kind == "merchant":
            self.sound.play("ui_select")
            self.state = "shop"
            return

        if kind == "npc":
            self._talk_to_npc(item)
            return

        if kind == "accessory":
            self.room_items[self.current_room].remove(item)
            aid = item["accessory"]
            if aid not in self.player["owned_accessories"]:
                self.player["owned_accessories"].append(aid)
            r = scale_rect(item["rect"])
            self.spawn_world_burst(r.centerx, r.centery, ACCESSORIES[aid]["color"], 20)
            self.equip_accessory(aid)
            return

        if kind == "crown":
            self.sound.play("victory")
            self.sound.play_music("title")
            self.unlock_achievement("crownbearer")
            self.state = "won"
            return

        if kind == "lore":
            self.sound.play("ui_select")
            self.message = item["lore_text"]
            entry = {"title": item["name"], "text": item["lore_text"]}
            if entry not in self.discovered_lore:
                self.discovered_lore.append(entry)
                self.spawn_world_text("Lore Recorded (J)", self.player_rect.centerx, self.player_rect.top, (175, 215, 255))
            if len(self.discovered_lore) >= 3:
                self.unlock_achievement("scholar")
            self.save_game()
            return

        if kind == "fountain":
            if self.current_room in self.fountain_used_rooms:
                self.message = "The sacred waters have already restored your strength."
                return
            self.fountain_used_rooms.add(self.current_room)
            self.player["health"] = self.player["max_health"]
            self.player["focus"] = self.player["max_focus"]
            self.sound.play("heal")
            self.spawn_world_burst(self.player_rect.centerx, self.player_rect.centery, (115, 235, 255), 18)
            self.spawn_world_text("Full HP & Focus!", self.player_rect.centerx, self.player_rect.top, (115, 240, 255))
            self.message = f"You drink from the {item['name']}. Health and Focus fully restored!"
            self.save_game()
            return

        if kind == "crate":
            self._smash_crate(item)
            return

        if kind == "chest":
            self.room_items[self.current_room].remove(item)
            r = scale_rect(item["rect"])
            self.spawn_world_burst(r.centerx, r.centery, (255, 215, 85), 22)
            self.stats["chests_opened"] += 1
            msg = self._grant_loot_bundle(item.get("loot", "gold_30_potion"), r.centerx, r.top)
            self.message = f"Opened {item['name']}! {msg}"
            if self.stats["chests_opened"] >= 3:
                self.unlock_achievement("treasure_hunter")
            self.save_game()
            return

        self.room_items[self.current_room].remove(item)
        if kind == "potion":
            self.player["consumables"]["potion"] += 1
            self.player["potions"] = self.player["consumables"]["potion"]
            self.sound.play("pickup")
            self.spawn_world_text("+1 Potion", self.player_rect.centerx, self.player_rect.top, (255, 120, 135))
            self.message = "Collected a Health Potion."
        elif kind == "weapon":
            wid = item["weapon"]
            weapon = WEAPONS[wid]
            if wid not in self.player["owned_weapons"]:
                self.player["owned_weapons"].append(wid)
            self.player["weapon"] = copy.deepcopy(weapon)
            self.sound.play("key")
            self.spawn_world_burst(self.player_rect.centerx, self.player_rect.centery, weapon["color"], 18)
            self.spawn_world_text(weapon["name"], self.player_rect.centerx, self.player_rect.top, (255, 220, 110))
            self.message = f"Equipped {weapon['name']} (+{weapon['damage']} ATK, {weapon['perk']})."
            if len(self.player["owned_weapons"]) >= len(WEAPONS):
                self.unlock_achievement("arsenal")
        elif kind == "key":
            self.player["inventory"].append(item["item_id"])
            self.sound.play("key")
            self.spawn_world_burst(self.player_rect.centerx, self.player_rect.centery, (255, 215, 85), 18)
            self.spawn_world_text(item["name"], self.player_rect.centerx, self.player_rect.top, (255, 220, 95))
            self.message = f"Found the {item['name']}! A sealed passage can now be opened."
        elif kind == "relic":
            self.player["inventory"].append(item["item_id"])
            self.sound.play("level_up")
            self.spawn_world_burst(self.player_rect.centerx, self.player_rect.centery, (95, 225, 255), 24)
            self.spawn_world_text("First Oath Recovered!", self.player_rect.centerx, self.player_rect.top, (110, 240, 255))
            self.message = f"Recovered the {item['name']}. The sealed Throne door in the Crypt awaits!"
        elif kind == "heart_crystal":
            self.player["max_health"] += 12
            self.player["health"] = min(self.player["max_health"], self.player["health"] + 12)
            self.sound.play("heal")
            self.spawn_world_text("+12 Max HP!", self.player_rect.centerx, self.player_rect.top, (255, 130, 165))
            self.message = "Absorbed Heart Crystal! Max Health increased by 12."
        elif kind == "focus_crystal":
            self.player["max_focus"] += 15
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 15)
            self.sound.play("heal")
            self.spawn_world_text("+15 Max Focus!", self.player_rect.centerx, self.player_rect.top, (115, 200, 255))
            self.message = "Absorbed Arcane Crystal! Max Focus increased by 15."
        elif kind == "whetstone":
            self.player["attack"] += 2
            self.sound.play("pickup")
            self.spawn_world_text("+2 Base ATK!", self.player_rect.centerx, self.player_rect.top, (255, 205, 125))
            self.message = "Honed your blade with the Whetstone! Base Attack increased by 2."

        self.save_game()

    # =========================================================================
    # TACTICAL & ANIMATED BATTLE ENGINE
    # =========================================================================

    def start_battle(self, enemy):
        self.show_full_map = False
        self.encountered_enemies.add(self.current_room)
        diff = DIFFICULTIES[self.player.get("difficulty", "heroic")]
        enemy_copy = copy.deepcopy(enemy)
        # Enemies grow stronger as the Crownbearer levels up, so no fight is trivial.
        lvl_gap = max(0, self.player["level"] - 1)
        hp_scale = diff["hp_mult"] * (1.0 + 0.06 * lvl_gap)
        atk_scale = diff["atk_mult"] * (1.0 + 0.04 * lvl_gap)
        enemy_copy["max_health"] = max(1, round(enemy_copy["max_health"] * hp_scale))
        enemy_copy["health"] = enemy_copy["max_health"]
        enemy_copy["attack"] = max(1, round(enemy_copy["attack"] * atk_scale))
        enemy_copy["skill_damage"] = max(1, round(enemy_copy["skill_damage"] * atk_scale))
        enemy_copy["experience"] = round(enemy_copy["experience"] * diff["reward_mult"])
        enemy_copy["gold"] = round(enemy_copy.get("gold", 20) * diff["reward_mult"])

        cls_id = self.player.get("class_id", "vanguard")
        acc = ACCESSORIES.get(self.player.get("accessory") or "")
        start_shield = (8 if cls_id == "vanguard" else 0) + (acc["start_shield"] if acc else 0)
        start_crit = cls_id == "shadowblade"

        self.battle = {
            "enemy": enemy_copy,
            "message": f"{enemy_copy['name']} appears! {enemy_copy.get('taunt', '')}",
            "phase": "menu",
            "anim_state": "menu",
            "anim_timer": 0.0,
            "guard": 0,
            "shield": start_shield,
            "regen": 0,
            "dodged": False,
            "next_crit": start_crit,
            "crown_charge": 20,
            "took_hp_damage": False,
            "enemy_burn": 0,
            "enemy_vuln": 0,
            "enemy_stun": 0,
            "enemy_chill": 0,
            "hero_burn": 0,
            "hero_weak": 0,
            "hero_poison": 0,
            "enraged": False,
            "hero_offset_x": 0.0,
            "enemy_offset_x": 0.0,
            "hero_flash": 0.0,
            "enemy_flash": 0.0,
            "popups": [],
            "vfx": [],
            "particles": [],
            "intent": None,
        }
        self._roll_enemy_intent()
        self.state = "battle"
        if enemy_copy.get("boss"):
            self.sound.play("boss_roar")
            self.sound.play_music("boss")
        else:
            self.sound.play("ui_select")
            self.sound.play_music("battle")

    def _roll_enemy_intent(self):
        enemy = self.battle["enemy"]
        if self.battle["enemy_stun"] > 0:
            self.battle["intent"] = {"kind": "stunned", "label": "STUNNED (Cannot act)", "damage": 0}
            return
        bonus = 3 if self.battle["enraged"] else 0
        if random.random() < enemy["skill_chance"]:
            dmg = enemy["skill_damage"] + bonus
            self.battle["intent"] = {"kind": "skill", "label": f"{enemy['skill_name']} (~{dmg} DMG)", "damage": dmg}
        else:
            dmg = enemy["attack"] + bonus
            self.battle["intent"] = {"kind": "attack", "label": f"Strike (~{dmg} DMG)", "damage": dmg}
        if self.battle["enemy_chill"] > 0:
            chilled = max(1, round(self.battle["intent"]["damage"] * 0.8))
            self.battle["intent"]["damage"] = chilled
            self.battle["intent"]["label"] += " [Chilled]"

    def _spawn_battle_popup(self, text, target, color=(255, 255, 255), big=False):
        x = 345 if target == "hero" else 925
        y = 235 if target == "hero" else 215
        x += random.randint(-28, 28)
        self.battle["popups"].append(
            {"text": text, "x": float(x), "y": float(y), "color": color, "life": 1.05, "max_life": 1.05, "big": big}
        )

    def _spawn_battle_vfx(self, kind, target, color):
        x = 345 if target == "hero" else 925
        y = 320 if target == "hero" else 310
        self.battle["vfx"].append({"kind": kind, "x": x, "y": y, "color": color, "life": 0.38, "max_life": 0.38})
        for _ in range(18):
            ang = random.uniform(0, math.tau)
            spd = random.uniform(70, 260)
            self.battle["particles"].append(
                {
                    "x": float(x),
                    "y": float(y),
                    "vx": math.cos(ang) * spd,
                    "vy": math.sin(ang) * spd - 40,
                    "color": color,
                    "size": random.randint(3, 7),
                    "life": random.uniform(0.28, 0.55),
                }
            )

    def handle_battle_event(self, key):
        if not self.battle or self.battle["anim_state"] != "menu":
            return

        if self.battle["phase"] == "skill":
            if key == pygame.K_ESCAPE:
                self.battle["phase"] = "menu"
                self.battle["message"] = "Choose your next move."
                self.sound.play("ui_move")
                return
            skill_index = {
                pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2, pygame.K_4: 3,
                pygame.K_5: 4, pygame.K_6: 5, pygame.K_7: 6, pygame.K_8: 7,
            }.get(key)
            if skill_index is not None:
                unlocked = [s for s in SKILL_ORDER if self.player["skills"][s] > 0]
                if skill_index < len(unlocked):
                    self.use_skill(unlocked[skill_index])
                else:
                    self.battle["message"] = "That skill slot is empty."
            return

        if self.battle["phase"] == "items":
            if key == pygame.K_ESCAPE:
                self.battle["phase"] = "menu"
                self.battle["message"] = "Choose your next move."
                self.sound.play("ui_move")
                return
            item_index = {pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2, pygame.K_4: 3, pygame.K_5: 4, pygame.K_6: 5}.get(key)
            if item_index is not None:
                cids = ["potion", "tonic", "firebomb", "frost_flask", "iron_scroll", "elixir"]
                self.use_battle_consumable(cids[item_index])
            return

        if key == pygame.K_1:
            self.perform_battle_action("attack")
        elif key == pygame.K_2:
            self.open_battle_skills()
        elif key == pygame.K_3:
            self.perform_battle_action("defend")
        elif key == pygame.K_4:
            self.open_battle_items()
        elif key in (pygame.K_5, pygame.K_SPACE) and self.battle["crown_charge"] >= 100:
            self.use_crownburst()

    def open_battle_skills(self):
        unlocked = [s for s in SKILL_ORDER if self.player["skills"][s] > 0]
        if unlocked:
            self.battle["phase"] = "skill"
            self.battle["message"] = "Choose a learned skill (ESC to go back)."
            self.sound.play("ui_move")
        else:
            self.battle["message"] = "No skills unlocked yet! Press K outside battle to learn skills."
            self.sound.play("door_locked")

    def open_battle_items(self):
        self.battle["phase"] = "items"
        self.battle["message"] = "Choose a battle item (ESC to go back)."
        self.sound.play("ui_move")

    def _add_crown_charge(self, amount):
        self.battle["crown_charge"] = min(100, self.battle["crown_charge"] + amount)

    def _apply_damage_to_enemy(self, raw_damage, can_crit=True, force_crit=False):
        enemy = self.battle["enemy"]
        crit_chance = self.crit_chance()
        is_crit = force_crit or (can_crit and random.random() < crit_chance)
        dmg = raw_damage
        if self.battle["enemy_vuln"] > 0:
            dmg = round(dmg * 1.25)
        if is_crit:
            dmg = round(dmg * 1.6)
            self.stats["crits"] += 1
            if self.stats["crits"] >= 10:
                self.unlock_achievement("crit_master")
        dmg = max(1, dmg)
        enemy["health"] -= dmg
        self.stats["damage_dealt"] += dmg
        self.battle["enemy_flash"] = 1.0
        self.screen_shake = 8.5 if is_crit else 4.5
        self._spawn_battle_popup(
            f"CRIT! -{dmg}" if is_crit else f"-{dmg}",
            "enemy",
            (255, 225, 85) if is_crit else (255, 115, 95),
            big=is_crit,
        )
        return dmg, is_crit

    def perform_battle_action(self, action):
        if self.battle["anim_state"] != "menu":
            return
        weapon = self.player["weapon"]

        if action == "attack":
            self.stats["turns"] += 1
            base = self.player["attack"] + weapon["damage"]
            if self.battle["hero_weak"] > 0:
                base = max(1, round(base * 0.75))
            forced_crit = self.battle["next_crit"]
            self.battle["next_crit"] = False
            dmg, is_crit = self._apply_damage_to_enemy(base, can_crit=True, force_crit=forced_crit)

            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 15)
            self._add_crown_charge(20)
            msg = f"{weapon['name']} strikes for {dmg} damage! (+15 MP)"
            if is_crit:
                msg = f"CRITICAL HIT! {msg}"
                self.sound.play("crit")
            elif weapon["id"] == "hunter_bow":
                self.sound.play("bow")
            else:
                self.sound.play("slash")

            perk = weapon.get("perk_type")
            if perk == "burn":
                self.battle["enemy_burn"] = max(self.battle["enemy_burn"], 2)
                self._spawn_battle_popup("BURN!", "enemy", (255, 155, 65))
                msg += " Ignited Burn!"
            elif perk == "shield":
                self.battle["shield"] += 4
                self._spawn_battle_popup("+4 Shield", "hero", (130, 230, 255))
            elif perk == "lifesteal":
                heal = max(2, dmg // 4)
                self.player["health"] = min(self.player["max_health"], self.player["health"] + heal)
                self._spawn_battle_popup(f"+{heal} HP", "hero", (105, 240, 145))
            elif perk == "chill":
                self.battle["enemy_chill"] = max(self.battle["enemy_chill"], 2)
                self._spawn_battle_popup("CHILLED!", "enemy", (140, 220, 255))
                msg += " Chilled the foe (-20% DMG)!"
            elif perk == "stun":
                if random.random() < 0.25:
                    self.battle["enemy_stun"] = 1
                    self._spawn_battle_popup("STUNNED!", "enemy", (255, 235, 110))
                    msg += " Stunned the foe!"

            self._spawn_battle_vfx("slash", "enemy", weapon["color"])
            self.battle["message"] = msg
            self.battle["hero_offset_x"] = 65.0
            self.battle["anim_state"] = "player_anim"
            self.battle["anim_timer"] = 0.42

        elif action == "defend":
            self.stats["turns"] += 1
            self.battle["guard"] = max(self.battle["guard"], 1)
            self.battle["shield"] += 6
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 25)
            self._add_crown_charge(25)
            self.sound.play("shield")
            self._spawn_battle_vfx("shield", "hero", (125, 230, 255))
            self._spawn_battle_popup("+6 Shield  +25 MP", "hero", (135, 225, 255))
            self.battle["message"] = "You brace behind a guard stance (+6 Shield, +25 MP, 50% DMG reduction)."
            self.battle["anim_state"] = "player_anim"
            self.battle["anim_timer"] = 0.36

        elif action == "potion":
            self.use_battle_consumable("potion")

    def use_battle_consumable(self, cid):
        if self.battle["anim_state"] != "menu":
            return
        count = self.player["consumables"].get(cid, 0)
        if count <= 0:
            self.battle["message"] = f"No {CONSUMABLES[cid]['name']}s remaining!"
            self.sound.play("door_locked")
            return

        if cid == "potion":
            if self.player["health"] >= self.player["max_health"]:
                self.battle["message"] = "Your health is already full!"
                return
            self.player["consumables"]["potion"] -= 1
            self.player["potions"] = self.player["consumables"]["potion"]
            self.player["health"] = min(self.player["max_health"], self.player["health"] + 28)
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 10)
            self.sound.play("heal")
            self._spawn_battle_vfx("heal", "hero", (100, 240, 145))
            self._spawn_battle_popup("+28 HP  +10 MP", "hero", (100, 240, 145))
            self.battle["message"] = f"Drank Health Potion! HP: {self.player['health']}/{self.player['max_health']}."
        elif cid == "tonic":
            self.player["consumables"]["tonic"] -= 1
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 35)
            self._add_crown_charge(15)
            self.sound.play("heal")
            self._spawn_battle_vfx("heal", "hero", (95, 185, 255))
            self._spawn_battle_popup("+35 MP", "hero", (115, 200, 255))
            self.battle["message"] = f"Drank Focus Tonic! Focus: {self.player['focus']}/{self.player['max_focus']}."
        elif cid == "firebomb":
            self.player["consumables"]["firebomb"] -= 1
            dmg, _ = self._apply_damage_to_enemy(26, can_crit=False)
            self.battle["enemy_burn"] = max(self.battle["enemy_burn"], 3)
            self.sound.play("bomb")
            self._spawn_battle_vfx("fire", "enemy", (255, 135, 55))
            self._spawn_battle_popup("BURN x3!", "enemy", (255, 155, 65))
            self.battle["message"] = f"Hurled Firebomb for {dmg} Fire damage and Burn x3!"
        elif cid == "frost_flask":
            self.player["consumables"]["frost_flask"] -= 1
            dmg, _ = self._apply_damage_to_enemy(18, can_crit=False)
            self.battle["enemy_stun"] = 1
            self.sound.play("frost")
            self._spawn_battle_vfx("shadow", "enemy", (140, 225, 255))
            self._spawn_battle_popup("FROZEN! STUNNED!", "enemy", (165, 235, 255))
            self.battle["message"] = f"Shattered Frost Flask for {dmg} Frost damage and froze the foe!"
        elif cid == "iron_scroll":
            self.player["consumables"]["iron_scroll"] -= 1
            self.battle["shield"] += 20
            self.battle["guard"] = max(self.battle["guard"], 2)
            self.sound.play("shield")
            self._spawn_battle_vfx("shield", "hero", (135, 225, 220))
            self._spawn_battle_popup("+20 Shield  Guard x2", "hero", (135, 235, 230))
            self.battle["message"] = "Invoked Iron Ward Scroll! (+20 Shield & Guard x2)"
        elif cid == "elixir":
            self.player["consumables"]["elixir"] -= 1
            self.player["health"] = self.player["max_health"]
            self.player["focus"] = self.player["max_focus"]
            self.battle["hero_burn"] = 0
            self.battle["hero_weak"] = 0
            self.battle["hero_poison"] = 0
            self.sound.play("heal")
            self._spawn_battle_vfx("crownburst", "hero", (255, 225, 130))
            self._spawn_battle_popup("FULL RESTORE!", "hero", (255, 235, 160))
            self.battle["message"] = "Drank the Elixir of Dawn! HP and Focus fully restored, all debuffs cleansed."

        self.stats["turns"] += 1
        self.battle["phase"] = "menu"
        self.battle["anim_state"] = "player_anim"
        self.battle["anim_timer"] = 0.40

    def use_crownburst(self):
        if self.battle["anim_state"] != "menu" or self.battle["crown_charge"] < 100:
            return
        self.stats["turns"] += 1
        self.stats["skills_cast"] += 1
        self.battle["crown_charge"] = 0
        raw = 30 + self.player["level"] * 6 + self.player["attack"] + self.player["weapon"]["damage"]
        dmg, _ = self._apply_damage_to_enemy(raw, force_crit=True)
        heal = max(8, round(self.player["max_health"] * 0.22))
        self.player["health"] = min(self.player["max_health"], self.player["health"] + heal)
        self.battle["enemy_stun"] = 1
        self.screen_shake = 14.0
        self.sound.play("crownburst")
        self._spawn_battle_vfx("crownburst", "enemy", (255, 220, 90))
        self._spawn_battle_popup(f"+{heal} HP", "hero", (110, 245, 160))
        self._spawn_battle_popup("CROWNBURST! STUNNED!", "enemy", (255, 225, 100), big=True)
        self.battle["hero_offset_x"] = 95.0
        self.battle["message"] = f"CROWNBURST unleashes royal light for {dmg} DMG, heals {heal} HP, and Stuns!"
        self.battle["phase"] = "menu"
        self.battle["anim_state"] = "player_anim"
        self.battle["anim_timer"] = 0.52

    def use_skill(self, skill_id):
        if self.battle["anim_state"] != "menu":
            return
        skill = SKILLS[skill_id]
        cost = skill["cost"]
        if self.player["focus"] < cost:
            self.battle["message"] = f"Not enough Focus! {skill['name']} requires {cost} Focus."
            self.sound.play("door_locked")
            return

        self.stats["turns"] += 1
        self.stats["skills_cast"] += 1
        self.player["focus"] -= cost
        self._add_crown_charge(25)
        level = self.player["skills"][skill_id]
        weapon = self.player["weapon"]
        staff_bonus = 3 if weapon["id"] == "ember_staff" else 0
        arc_mult = 1.2 if self.player["class_id"] == "arcanist" else 1.0

        if skill_id == "power_strike":
            raw = round((self.player["attack"] + weapon["damage"] + 6 + level * 4 + staff_bonus) * arc_mult)
            dmg, _ = self._apply_damage_to_enemy(raw, can_crit=True)
            self.sound.play("crit")
            self._spawn_battle_vfx("slash", "enemy", skill["color"])
            stun_msg = ""
            if random.random() < 0.40:
                self.battle["enemy_stun"] = 1
                self._spawn_battle_popup("STUNNED!", "enemy", (255, 235, 110))
                stun_msg = " Enemy Stunned!"
            self.battle["message"] = f"Power Strike smashes for {dmg} damage!{stun_msg}"
            self.battle["hero_offset_x"] = 72.0

        elif skill_id == "healing_light":
            heal = round((14 + level * 7) * arc_mult)
            self.player["health"] = min(self.player["max_health"], self.player["health"] + heal)
            self.battle["regen"] = max(self.battle["regen"], 2)
            self.sound.play("heal")
            self._spawn_battle_vfx("heal", "hero", skill["color"])
            self._spawn_battle_popup(f"+{heal} HP  +Regen", "hero", (105, 245, 155))
            self.battle["message"] = f"Healing Light restores {heal} HP and grants 2 turns of Regen!"

        elif skill_id == "whirlwind":
            raw = round((self.player["attack"] + weapon["damage"] + 8 + level * 5 + staff_bonus) * arc_mult)
            dmg, _ = self._apply_damage_to_enemy(raw, can_crit=True)
            self.battle["enemy_vuln"] = max(self.battle["enemy_vuln"], 2)
            self.sound.play("slash")
            self._spawn_battle_vfx("whirlwind", "enemy", skill["color"])
            self._spawn_battle_popup("VULNERABLE!", "enemy", (135, 205, 255))
            self.battle["message"] = f"Whirlwind slashes for {dmg} damage and exposes armor (+25% DMG taken)!"
            self.battle["hero_offset_x"] = 68.0

        elif skill_id == "ember_bolt":
            raw = round((self.player["attack"] + weapon["damage"] + 11 + level * 6 + staff_bonus) * arc_mult)
            dmg, _ = self._apply_damage_to_enemy(raw, can_crit=True)
            self.battle["enemy_burn"] = max(self.battle["enemy_burn"], 3)
            self.sound.play("fire")
            self._spawn_battle_vfx("fire", "enemy", skill["color"])
            self._spawn_battle_popup("BURN x3!", "enemy", (255, 155, 65))
            self.battle["message"] = f"Ember Bolt blasts for {dmg} fire damage and inflicts Burn!"
            self.battle["hero_offset_x"] = 35.0

        elif skill_id == "guardian_oath":
            heal = round((9 + level * 5) * arc_mult)
            shield_gain = 10 + level * 4
            self.player["health"] = min(self.player["max_health"], self.player["health"] + heal)
            self.battle["shield"] += shield_gain
            self.battle["guard"] = max(self.battle["guard"], 1 + level)
            self.sound.play("shield")
            self._spawn_battle_vfx("shield", "hero", skill["color"])
            self._spawn_battle_popup(f"+{heal} HP  +{shield_gain} Shield", "hero", (130, 235, 230))
            self.battle["message"] = f"Guardian Oath restores {heal} HP, grants {shield_gain} Shield, and halves damage!"

        elif skill_id == "shadow_step":
            raw = round((self.player["attack"] + weapon["damage"] + 11 + level * 5 + staff_bonus) * arc_mult)
            dmg, _ = self._apply_damage_to_enemy(raw, force_crit=True)
            self.battle["dodged"] = True
            self.battle["next_crit"] = True
            self.sound.play("shadow")
            self._spawn_battle_vfx("shadow", "enemy", skill["color"])
            self._spawn_battle_popup("EVADE READY!", "hero", (200, 150, 255))
            self.battle["message"] = f"Shadow Step critically strikes for {dmg} damage and readies an Evade!"
            self.battle["hero_offset_x"] = 85.0

        elif skill_id == "solar_flash":
            raw = round((self.player["attack"] + weapon["damage"] + 14 + level * 6 + staff_bonus) * arc_mult)
            dmg, _ = self._apply_damage_to_enemy(raw, can_crit=True)
            self.battle["enemy_burn"] = max(self.battle["enemy_burn"], 3)
            heal = max(10, round(self.player["max_health"] * 0.20))
            self.player["health"] = min(self.player["max_health"], self.player["health"] + heal)
            self.battle["shield"] += 10
            self.sound.play("fire")
            self._spawn_battle_vfx("crownburst", "enemy", skill["color"])
            self._spawn_battle_popup(f"+{heal} HP  +10 Shield", "hero", (255, 235, 160))
            self.battle["message"] = f"Solar Flash sears the foe for {dmg} radiant damage, burns it, heals {heal} HP, and grants +10 Shield!"
            self.battle["hero_offset_x"] = 40.0

        elif skill_id == "frost_nova":
            raw = round((self.player["attack"] + weapon["damage"] + 12 + level * 6 + staff_bonus) * arc_mult)
            dmg, _ = self._apply_damage_to_enemy(raw, can_crit=True)
            self.battle["enemy_chill"] = max(self.battle["enemy_chill"], 2)
            self.sound.play("frost")
            self._spawn_battle_vfx("whirlwind", "enemy", skill["color"])
            extra = ""
            if random.random() < 0.60:
                self.battle["enemy_stun"] = 1
                self._spawn_battle_popup("STUNNED!", "enemy", (190, 240, 255))
                extra = " Enemy Stunned!"
            self.battle["message"] = f"Frost Nova erupts for {dmg} frost damage and Chills the foe (-20% DMG)!{extra}"
            self.battle["hero_offset_x"] = 40.0

        self.battle["phase"] = "menu"
        self.battle["anim_state"] = "player_anim"
        self.battle["anim_timer"] = 0.45

    def update_battle(self, dt):
        b = self.battle
        if not b:
            return

        b["hero_offset_x"] = max(0.0, b["hero_offset_x"] - 220 * dt)
        b["enemy_offset_x"] = min(0.0, b["enemy_offset_x"] + 220 * dt)
        b["hero_flash"] = max(0.0, b["hero_flash"] - 4.0 * dt)
        b["enemy_flash"] = max(0.0, b["enemy_flash"] - 4.0 * dt)

        b["popups"] = [p for p in b["popups"] if self._update_battle_popup(p, dt)]
        b["vfx"] = [v for v in b["vfx"] if self._decay_particle(v, dt)]
        active_bp = []
        for p in b["particles"]:
            p["life"] -= dt
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] += 260 * dt
            if p["life"] > 0:
                active_bp.append(p)
        b["particles"] = active_bp

        if b["anim_state"] == "menu":
            return

        b["anim_timer"] -= dt
        if b["anim_timer"] > 0:
            return

        enemy = b["enemy"]
        if b["anim_state"] == "player_anim":
            if enemy["health"] <= 0:
                self.finish_battle()
                return
            if enemy.get("boss") and not b["enraged"] and enemy["health"] <= enemy["max_health"] * 0.5:
                b["enraged"] = True
                self.screen_shake = 12.0
                self.sound.play("boss_roar")
                b["message"] = enemy.get("enrage_text", f"{enemy['name']} enters a furious rage!")
                self._spawn_battle_popup("ENRAGED!", "enemy", (255, 85, 85), big=True)
            b["anim_state"] = "enemy_pause"
            b["anim_timer"] = 0.34

        elif b["anim_state"] == "enemy_pause":
            self._execute_enemy_turn()

        elif b["anim_state"] == "enemy_anim":
            if self.player["health"] <= 0:
                self.player["health"] = 0
                self.state = "game_over"
                self.battle = None
                self.sound.play("defeat")
                self.sound.play_music("title")
                return
            if enemy["health"] <= 0:
                self.finish_battle()
                return

            if b["regen"] > 0:
                b["regen"] -= 1
                heal = 6
                self.player["health"] = min(self.player["max_health"], self.player["health"] + heal)
                self._spawn_battle_popup(f"+{heal} Regen", "hero", (105, 240, 155))

            focus_regen = 10 if self.player["class_id"] == "arcanist" else 6
            acc = ACCESSORIES.get(self.player.get("accessory") or "")
            if acc:
                focus_regen += acc["regen_mp"]
                if acc["regen_hp"] > 0:
                    self.player["health"] = min(self.player["max_health"], self.player["health"] + acc["regen_hp"])
                    self._spawn_battle_popup(f"+{acc['regen_hp']} HP", "hero", (105, 240, 155))
                if acc["regen_mp"] > 0:
                    self._spawn_battle_popup(f"+{acc['regen_mp']} MP", "hero", (120, 195, 255))
            self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + focus_regen)

            if b["enemy_vuln"] > 0:
                b["enemy_vuln"] -= 1
            if b["enemy_chill"] > 0:
                b["enemy_chill"] -= 1
            if b["hero_weak"] > 0:
                b["hero_weak"] -= 1
            if b["hero_burn"] > 0:
                b["hero_burn"] -= 1
                self.player["health"] -= 4
                self._spawn_battle_popup("-4 BURN", "hero", (255, 145, 55))
            if b["hero_poison"] > 0:
                b["hero_poison"] -= 1
                self.player["health"] -= 3
                self._spawn_battle_popup("-3 POISON", "hero", (130, 225, 120))
            if self.player["health"] <= 0:
                self.player["health"] = 0
                self.state = "game_over"
                self.battle = None
                self.sound.play("defeat")
                self.sound.play_music("title")
                return

            self._roll_enemy_intent()
            b["anim_state"] = "menu"

    def _update_battle_popup(self, p, dt):
        p["life"] -= dt
        p["y"] -= 38 * dt
        return p["life"] > 0

    def _execute_enemy_turn(self):
        b = self.battle
        enemy = b["enemy"]

        if b["enemy_burn"] > 0:
            b["enemy_burn"] -= 1
            burn_dmg = 4
            enemy["health"] -= burn_dmg
            b["enemy_flash"] = 0.8
            self._spawn_battle_popup(f"-{burn_dmg} BURN", "enemy", (255, 145, 55))
            if enemy["health"] <= 0:
                b["anim_state"] = "enemy_anim"
                b["anim_timer"] = 0.35
                return

        if b["enemy_stun"] > 0:
            b["enemy_stun"] -= 1
            b["message"] = f"{enemy['name']} is stunned and loses its turn!"
            b["anim_state"] = "enemy_anim"
            b["anim_timer"] = 0.40
            return

        if b["dodged"]:
            b["dodged"] = False
            self.sound.play("dodge")
            self._spawn_battle_popup("EVADED!", "hero", (175, 130, 255), big=True)
            b["message"] = f"You vanish into shadow and evade {enemy['name']}'s attack!"
            b["anim_state"] = "enemy_anim"
            b["anim_timer"] = 0.42
            return

        intent = b["intent"]
        bonus = 3 if b["enraged"] else 0
        if intent and intent["kind"] == "skill":
            damage = enemy["skill_damage"] + bonus + random.randint(-2, 2)
            attack_text = f"{enemy['name']} unleashes {enemy['skill_name']} for {damage} damage!"
            vfx_color = (255, 110, 65)
        else:
            damage = enemy["attack"] + bonus + random.randint(-1, 2)
            attack_text = f"{enemy['name']} strikes for {damage} damage!"
            vfx_color = (230, 95, 95)

        if b["enemy_chill"] > 0:
            damage = max(1, round(damage * 0.8))
            attack_text += " (Chilled)"

        if b["guard"] > 0:
            damage = max(1, damage // 2)
            b["guard"] -= 1
            attack_text += " (Guarded!)"

        absorbed = min(b["shield"], damage)
        b["shield"] -= absorbed
        net_dmg = damage - absorbed

        if net_dmg > 0:
            b["took_hp_damage"] = True
            self._add_crown_charge(10)

        if intent and intent["kind"] == "skill" and net_dmg > 0:
            eff = enemy.get("status_effect")
            acc_id = self.player.get("accessory")
            if eff == "burn" and acc_id != "dragon_talisman":
                b["hero_burn"] = max(b["hero_burn"], 2)
                attack_text += " You are Burning!"
            elif eff == "weak":
                b["hero_weak"] = max(b["hero_weak"], 2)
                attack_text += " You feel Weakened!"
            elif eff == "poison":
                b["hero_poison"] = max(b["hero_poison"], 3)
                attack_text += " You are Poisoned!"

        self.player["health"] -= net_dmg
        b["enemy_offset_x"] = -65.0
        b["hero_flash"] = 1.0 if net_dmg > 0 else 0.4
        self.screen_shake = 7.5 if net_dmg >= 12 else 4.0
        self.sound.play("player_hurt" if net_dmg > 0 else "shield")
        self._spawn_battle_vfx("enemy_hit", "hero", vfx_color)
        if absorbed > 0 and net_dmg == 0:
            self._spawn_battle_popup("BLOCKED!", "hero", (130, 230, 255))
        elif absorbed > 0:
            self._spawn_battle_popup(f"-{net_dmg} ({absorbed} BLK)", "hero", (255, 135, 120))
        else:
            self._spawn_battle_popup(f"-{net_dmg}", "hero", (255, 95, 95), big=net_dmg >= 14)

        b["message"] = attack_text
        b["anim_state"] = "enemy_anim"
        b["anim_timer"] = 0.45

    def finish_battle(self):
        enemy = self.battle["enemy"]
        took_dmg = self.battle["took_hp_damage"]
        level_message = self.gain_experience(enemy["experience"])
        gold_gain = enemy.get("gold", 20)
        self.player["gold"] += gold_gain
        self.stats["gold_earned"] += gold_gain
        self.defeated_enemies.add(self.current_room)
        self.player["focus"] = min(self.player["max_focus"], self.player["focus"] + 15)
        self.battle = None
        self.state = "playing"
        self.sound.play("pickup")
        self.sound.play_music("explore")
        self.spawn_world_text(f"+{enemy['experience']} XP  +{gold_gain}g", self.player_rect.centerx, self.player_rect.top, (255, 225, 115))
        self.message = f"Defeated {enemy['name']} (+{enemy['experience']} XP, +{gold_gain} Gold)! {level_message}"

        self.unlock_achievement("first_blood")
        if not took_dmg:
            self.unlock_achievement("untouchable")
        if self.current_room == "throne":
            self.unlock_achievement("wyrmslayer")
        if self.current_room == "depths":
            self.unlock_achievement("dragon_slayer")
        if self.stats["gold_earned"] >= 500:
            self.unlock_achievement("rich")

        if self.current_room == "sanctum":
            self.sound.play("victory")
            self.sound.play_music("title")
            self.unlock_achievement("crownbearer")
            self.state = "won"
        else:
            self.save_game()

    def gain_experience(self, amount):
        self.player["experience"] += amount
        messages = []
        leveled = False
        while self.player["experience"] >= self.player["experience_to_next"]:
            self.player["experience"] -= self.player["experience_to_next"]
            self.player["level"] += 1
            self.player["max_health"] += 10
            self.player["health"] = self.player["max_health"]
            self.player["max_focus"] += 5
            self.player["focus"] = self.player["max_focus"]
            self.player["attack"] += 2
            self.player["skill_points"] += 1
            self.player["experience_to_next"] += 35
            leveled = True
            messages.append(f"Level Up! Now Level {self.player['level']} (+1 Skill Point)!")
        if leveled:
            self.sound.play("level_up")
            if self.player["level"] >= 10:
                self.unlock_achievement("level_ten")
        return " ".join(messages)

    def upgrade_skill(self, skill):
        skill_data = SKILLS[skill]
        prerequisite = skill_data["prerequisite"]

        if prerequisite and self.player["skills"][prerequisite] <= 0:
            self.sound.play("door_locked")
            self.message = f"{skill_data['name']} requires {SKILLS[prerequisite]['name']} first."
            return
        if self.player["skills"][skill] >= 3:
            self.sound.play("door_locked")
            self.message = f"{skill_data['name']} is already at maximum level (3/3)."
            return
        if self.player["skill_points"] <= 0:
            self.sound.play("door_locked")
            self.message = "You have no Skill Points available."
            return

        self.player["skill_points"] -= 1
        self.player["skills"][skill] += 1
        self.sound.play("level_up")
        self.message = f"{skill_data['name']} upgraded to Level {self.player['skills'][skill]}!"
        self.save_game()

    def quest_text(self):
        if "library_key" not in self.player["inventory"]:
            return "Explore Library for Library Key"
        if "armory_key" not in self.player["inventory"]:
            return "Explore Armory for Armory Key"
        if "forest_relic" not in self.player["inventory"]:
            return "Claim the First Oath in Shrine"
        if "crown_key" not in self.player["inventory"]:
            return "Slay Ash Wyrm in Throne Room"
        if "sanctum" not in self.defeated_enemies:
            return "Defeat Crown Keeper in Sanctum"
        return "Claim the Shattered Crown!"

    # =========================================================================
    # RENDERING PIPELINE
    # =========================================================================

    def draw(self):
        self.button_rects = {}
        shake_x = round(random.uniform(-self.screen_shake, self.screen_shake)) if self.screen_shake > 0 else 0
        shake_y = round(random.uniform(-self.screen_shake, self.screen_shake)) if self.screen_shake > 0 else 0

        if self.state == "title":
            self.draw_title()
        elif self.state == "class_select":
            self.draw_class_select()
        else:
            self.draw_world(shake_x, shake_y)

            if self.state == "story":
                self.draw_story()
            elif self.state == "ability_tree":
                self.draw_ability_tree()
            elif self.state == "inventory":
                self.draw_inventory()
            elif self.state == "status":
                self.draw_status()
            elif self.state == "journal":
                self.draw_journal()
            elif self.state == "shop":
                self.draw_shop()
            elif self.state == "bestiary":
                self.draw_bestiary()
            elif self.state == "pause":
                self.draw_pause()
            elif self.state == "battle":
                self.draw_battle(shake_x, shake_y)
            elif self.state == "game_over":
                self.draw_end_screen("THE CROWNBEARER HAS FALLEN", "Press R to begin again", won=False)
            elif self.state == "won":
                self.draw_end_screen("ASTERIA IS RESTORED", "Press R to begin a new journey", won=True)

        self.draw_toasts()

        if self.room_fade > 0:
            fade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            fade.fill((8, 10, 16, min(255, int(self.room_fade * 220))))
            self.screen.blit(fade, (0, 0))

        pygame.display.flip()

    def draw_toasts(self):
        for idx, t in enumerate(self.toasts):
            alpha = min(255, int(255 * min(1.0, t["life"] / 0.5)))
            box = pygame.Surface((330, 58), pygame.SRCALPHA)
            pygame.draw.rect(box, (22, 30, 44, int(alpha * 0.92)), box.get_rect(), border_radius=12)
            pygame.draw.rect(box, (255, 210, 85, alpha), box.get_rect(), 2, border_radius=12)
            t1 = self.small_font.render(t["title"], True, (255, 220, 100))
            t2 = self.tiny_font.render(t["desc"], True, (225, 232, 242))
            box.blit(t1, (14, 10))
            box.blit(t2, (14, 34))
            self.screen.blit(box, (WIDTH - 348, PLAY_TOP + 148 + idx * 66))

    def draw_world(self, sx=0, sy=0):
        room = ROOMS[self.current_room]
        self.screen.fill((12, 16, 23))
        self.screen.blit(self.room_surfaces[self.current_room], (sx, PLAY_TOP + sy))

        if self.current_room == "courtyard":
            draw_courtyard_fountain_water(self.screen, self.animation_time, "courtyard" in self.defeated_enemies)

        draw_torches(self.screen, self.animation_time, self.current_room)
        self.draw_ambient_particles()

        for door in room["doors"]:
            locked = bool(
                (door["requires"] and door["requires"] not in self.player["inventory"])
                or (door.get("requires_enemy") and door["requires_enemy"] not in self.defeated_enemies)
            )
            draw_door_portal(self.screen, door, locked, self.animation_time, self.small_font)

        for item in self.room_items.get(self.current_room, []):
            locked = bool(item.get("requires_enemy") and item["requires_enemy"] not in self.defeated_enemies)
            draw_item_sprite(self.screen, item, self.animation_time, self.small_font, locked=locked)

        if self.current_room in ENEMIES and self.current_room not in self.defeated_enemies:
            self.draw_world_enemy(ENEMIES[self.current_room])

        cls = CLASSES[self.player.get("class_id", "vanguard")]

        for ghost in self.afterimages:
            alpha = int(120 * ghost["life"] / 0.22)
            gs = pygame.Surface((90, 90), pygame.SRCALPHA)
            draw_hero(
                gs, 45, 78, scale=1.0, facing=ghost["facing"],
                weapon_id=self.player["weapon"]["id"], anim_time=self.animation_time,
                cape_color=cls["cape"], armor_color=cls["color"],
            )
            gs.set_alpha(alpha)
            self.screen.blit(gs, (ghost["x"] - 45, ghost["y"] - 78))

        for particle in self.walk_dust:
            alpha = round(130 * particle["life"] / 0.42)
            dust = pygame.Surface((12, 12), pygame.SRCALPHA)
            pygame.draw.circle(dust, (210, 195, 165, alpha), (6, 6), 5)
            self.screen.blit(dust, (particle["x"] - 6, particle["y"] - 6))

        for p in self.world_particles:
            alpha = max(0, min(255, int(255 * p["life"] / p["max_life"])))
            ps = pygame.Surface((p["size"] * 2, p["size"] * 2), pygame.SRCALPHA)
            pygame.draw.circle(ps, (*p["color"], alpha), (p["size"], p["size"]), p["size"])
            self.screen.blit(ps, (round(p["x"] - p["size"]), round(p["y"] - p["size"])))

        draw_hero(
            self.screen,
            self.player_rect.centerx + sx,
            self.player_rect.bottom + sy,
            scale=1.0,
            facing=self.player_facing,
            moving=self.player_moving,
            walk_cycle=self.walk_cycle,
            weapon_id=self.player["weapon"]["id"],
            anim_time=self.animation_time,
            cape_color=cls["cape"],
            armor_color=cls["color"],
        )

        if self.state == "playing":
            near = self._nearest_interactable()
            if near:
                r = scale_rect(near["rect"])
                verb_map = {"merchant": "Shop", "npc": "Talk", "crate": "Smash", "chest": "Open", "fountain": "Drink"}
                verb = verb_map.get(near["kind"], "Inspect")
                prompt = f"[E] {verb}: {near['name']}"
                txt = self.small_font.render(prompt, True, (255, 235, 125))
                pill = pygame.Rect(r.centerx - txt.get_width() // 2 - 10, r.top - 34, txt.get_width() + 20, 26)
                pygame.draw.rect(self.screen, (18, 24, 36), pill, border_radius=8)
                pygame.draw.rect(self.screen, (245, 200, 90), pill, 2, border_radius=8)
                self.screen.blit(txt, (pill.x + 10, pill.y + 5))

        for ft in self.floating_world_texts:
            alpha = int(255 * min(1.0, ft["life"] / 0.5))
            surf = self.font.render(ft["text"], True, ft["color"])
            surf.set_alpha(alpha)
            self.screen.blit(surf, surf.get_rect(center=(round(ft["x"]), round(ft["y"]))))

        self.draw_minimap_corner()
        if self.show_full_map and self.state == "playing":
            self.draw_full_map_overlay()

        self.draw_hud()
        self.draw_message()

    def draw_world_enemy(self, enemy):
        rect = scale_rect(enemy["rect"])
        draw_enemy_sprite(self.screen, enemy, rect.centerx, rect.bottom, scale=1.0, anim_time=self.animation_time)
        dist = math.hypot(self.player_rect.centerx - rect.centerx, self.player_rect.centery - rect.centery)
        if dist < 175:
            pulse = 0.5 + 0.5 * math.sin(self.animation_time * 9)
            warn = self.font.render("!", True, (255, 95, 85))
            self.screen.blit(warn, (rect.centerx - 4, rect.top - 58 - round(pulse * 5)))

        self.draw_text(
            enemy["name"],
            rect.centerx - self.small_font.size(enemy["name"])[0] // 2,
            rect.top - 34,
            (255, 240, 230),
            self.small_font,
        )
        self.draw_health_bar(rect.left, rect.top - 12, rect.width, 8, enemy["health"], enemy["max_health"], (225, 72, 72))

    def draw_ambient_particles(self):
        for particle in self.ambient_particles:
            particle["y"] -= particle["speed"] * 0.016
            particle["x"] += particle["drift"] * 0.008
            if particle["y"] < PLAY_TOP:
                particle["y"] = PLAY_BOTTOM
                particle["x"] = random.randrange(WIDTH)
            pulse = 0.55 + 0.45 * math.sin(self.animation_time * 2 + particle["phase"])
            if self.current_room == "throne":
                color = (round(235 * pulse + 20), round(110 * pulse + 25), 45)
            elif self.current_room == "forest":
                color = (round(120 * pulse + 60), round(220 * pulse + 30), 140)
            elif self.current_room == "vault":
                color = (round(220 * pulse + 35), round(185 * pulse + 30), 65)
            else:
                color = (round(155 + 95 * pulse), round(185 + 65 * pulse), round(215 + 40 * pulse))
            pygame.draw.circle(self.screen, color, (round(particle["x"]), round(particle["y"])), particle["size"])

    def draw_minimap_corner(self):
        map_rect = pygame.Rect(WIDTH - 154, PLAY_TOP + 12, 140, 128)
        bg = pygame.Surface((map_rect.width, map_rect.height), pygame.SRCALPHA)
        pygame.draw.rect(bg, (14, 19, 29, 195), bg.get_rect(), border_radius=10)
        pygame.draw.rect(bg, (75, 110, 150, 220), bg.get_rect(), 2, border_radius=10)
        self.screen.blit(bg, map_rect.topleft)

        self.button_rects["hud_map"] = map_rect
        self.draw_text("MAP [TAB]", map_rect.x + 10, map_rect.y + 6, (150, 185, 220), self.tiny_font)

        cell_w, cell_h = 16, 13
        step_x, step_y = 20, 22
        ox, oy = map_rect.x + 12, map_rect.y + 26
        for rid, rdata in ROOMS.items():
            if rid not in self.visited_rooms:
                continue
            gx, gy = rdata["map_pos"]
            c1 = (ox + gx * step_x + cell_w // 2, oy + gy * step_y + cell_h // 2)
            for door in rdata["doors"]:
                dest = door["destination"]
                dgx, dgy = ROOMS[dest]["map_pos"]
                c2 = (ox + dgx * step_x + cell_w // 2, oy + dgy * step_y + cell_h // 2)
                pygame.draw.line(self.screen, (85, 115, 145), c1, c2, 1)

        for rid, rdata in ROOMS.items():
            if rid == "vault" and rid not in self.visited_rooms and "crypt" not in self.defeated_enemies:
                continue
            gx, gy = rdata["map_pos"]
            r = pygame.Rect(ox + gx * step_x, oy + gy * step_y, cell_w, cell_h)
            if rid == self.current_room:
                col = (245, 200, 80)
            elif rid in self.visited_rooms:
                col = (68, 108, 145)
            else:
                col = (34, 42, 54)
            pygame.draw.rect(self.screen, col, r, border_radius=4)
            pygame.draw.rect(self.screen, (145, 175, 205), r, 1, border_radius=4)
            if rid in ENEMIES and rid not in self.defeated_enemies and rid in self.visited_rooms:
                pygame.draw.circle(self.screen, (235, 75, 75), r.center, 3)

    def draw_full_map_overlay(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 195))
        self.screen.blit(overlay, (0, 0))
        panel = pygame.Rect(120, 95, 1040, 540)
        pygame.draw.rect(self.screen, (22, 29, 42), panel, border_radius=20)
        pygame.draw.rect(self.screen, (95, 140, 185), panel, 3, border_radius=20)
        self.draw_text("WORLD MAP OF ASTERIA", 170, 118, (255, 210, 90), self.title_font)
        self.draw_text("Press TAB or ESC to close", 860, 132, (175, 195, 215), self.small_font)

        max_gx = max(r["map_pos"][0] for r in ROOMS.values())
        max_gy = max(r["map_pos"][1] for r in ROOMS.values())
        area = pygame.Rect(170, 186, 940, 412)
        gap_x, gap_y = 14, 14
        cw = (area.width - gap_x * max_gx) // (max_gx + 1)
        ch = (area.height - gap_y * max_gy) // (max_gy + 1)

        def cell_rect(rid):
            gx, gy = ROOMS[rid]["map_pos"]
            return pygame.Rect(area.x + gx * (cw + gap_x), area.y + gy * (ch + gap_y), cw, ch)

        def hidden(rid):
            return rid == "vault" and rid not in self.visited_rooms and "crypt" not in self.defeated_enemies

        for rid, rdata in ROOMS.items():
            if hidden(rid):
                continue
            c1 = cell_rect(rid).center
            for door in rdata["doors"]:
                dest = door["destination"]
                if hidden(dest):
                    continue
                c2 = cell_rect(dest).center
                locked = (door["requires"] and door["requires"] not in self.player["inventory"]) or (
                    door.get("requires_enemy") and door["requires_enemy"] not in self.defeated_enemies
                )
                pygame.draw.line(self.screen, (200, 80, 80) if locked else (95, 175, 130), c1, c2, 3)

        for rid, rdata in ROOMS.items():
            if hidden(rid):
                continue
            r = cell_rect(rid)
            is_cur = rid == self.current_room
            visited = rid in self.visited_rooms
            bg = (85, 125, 165) if is_cur else ((44, 62, 84) if visited else (28, 34, 46))
            pygame.draw.rect(self.screen, bg, r, border_radius=10)
            pygame.draw.rect(self.screen, (255, 215, 95) if is_cur else (120, 155, 190), r, 3 if is_cur else 2, border_radius=10)
            name = rdata["name"].replace("The ", "") if visited else "Unexplored"
            self.draw_text(name, r.x + 8, r.y + 8, (255, 255, 255) if visited else (120, 135, 150), self.tiny_font, max_width=cw - 16)
            if visited and rid in ENEMIES and rid not in self.defeated_enemies:
                self.draw_text("Guardian Alive", r.x + 8, r.y + 34, (255, 115, 115), self.tiny_font, max_width=cw - 16)
            elif visited and self.room_items.get(rid):
                self.draw_text(f"{len(self.room_items[rid])} Object(s)", r.x + 8, r.y + 34, (145, 225, 175), self.tiny_font, max_width=cw - 16)

    def draw_hud(self):
        room = ROOMS[self.current_room]
        pygame.draw.rect(self.screen, (13, 17, 24), (0, 0, WIDTH, PLAY_TOP))
        pygame.draw.line(self.screen, (80, 120, 160), (0, PLAY_TOP - 2), (WIDTH, PLAY_TOP - 2), 3)

        panels = [
            pygame.Rect(12, 10, 96, 82),
            pygame.Rect(118, 10, 315, 82),
            pygame.Rect(443, 10, 215, 82),
            pygame.Rect(668, 10, 278, 82),
            pygame.Rect(956, 10, 312, 82),
        ]
        for panel in panels:
            pygame.draw.rect(self.screen, (24, 33, 46), panel, border_radius=12)
            pygame.draw.rect(self.screen, (65, 100, 140), panel, 2, border_radius=12)

        self.draw_text("LEVEL", 28, 17, (150, 185, 215), self.tiny_font)
        self.draw_text(str(self.player["level"]), 44, 38, (255, 220, 110), self.title_font)

        self.draw_text("HP", 132, 20, (165, 220, 175), self.small_font)
        self.draw_health_bar(172, 18, 246, 20, self.player["health"], self.player["max_health"], (65, 195, 95))
        self.draw_text(f"{self.player['health']}/{self.player['max_health']}", 180, 20, (255, 255, 255), self.tiny_font)

        self.draw_text("MP", 132, 48, (135, 195, 255), self.small_font)
        self.draw_health_bar(172, 46, 246, 18, self.player["focus"], self.player["max_focus"], (65, 145, 240))
        self.draw_text(f"{self.player['focus']}/{self.player['max_focus']}", 180, 47, (255, 255, 255), self.tiny_font)

        dash_ready = self.dash_cooldown <= 0
        self.draw_text(
            "DASH READY [SPACE]" if dash_ready else f"DASH {self.dash_cooldown:.1f}s",
            172, 71,
            (130, 235, 255) if dash_ready else (130, 145, 165),
            self.tiny_font,
        )

        self.draw_text("EXPERIENCE", 456, 18, (150, 180, 210), self.tiny_font)
        self.draw_health_bar(456, 38, 188, 18, self.player["experience"], self.player["experience_to_next"], (105, 145, 235))
        self.draw_text(f"{self.player['experience']}/{self.player['experience_to_next']}", 462, 39, (255, 255, 255), self.tiny_font)
        sp = self.player["skill_points"]
        self.draw_text(f"SP: {sp}" + (" (!)" if sp > 0 else ""), 456, 66, (255, 215, 90) if sp > 0 else (175, 185, 200), self.small_font)
        self.draw_text(f"GOLD: {self.player['gold']}g", 554, 66, (255, 215, 85), self.small_font)

        pot_cnt = self.player["consumables"].get("potion", 0)
        self.draw_text(f"WEAPON: {self.player['weapon']['name']}", 682, 18, (255, 225, 130), self.small_font, max_width=252)
        self.draw_text(f"POTIONS: {pot_cnt} [Q]   TONICS: {self.player['consumables'].get('tonic', 0)}", 682, 42, (235, 175, 185), self.small_font, max_width=252)
        self.draw_text(f"ATK: {self.player['attack']}+{self.player['weapon']['damage']}   KEYS: {len(self.player['inventory'])}", 682, 66, (180, 205, 230), self.small_font, max_width=252)

        self.draw_text(room["name"], 970, 16, (255, 210, 90), self.font, max_width=232)
        self.draw_text("QUEST: " + self.quest_text(), 970, 44, (220, 230, 240), self.small_font, max_width=240)

        nav_items = [
            ("hud_skills", "[K]Skill", 970),
            ("hud_inv", "[I]Bag", 1026),
            ("hud_status", "[C]Stat", 1076),
            ("hud_journal", "[J]Lore", 1132),
            ("hud_bestiary", "[V]Foes", 1188),
        ]
        for tag, lbl, nx in nav_items:
            r = pygame.Rect(nx, 67, 54, 20)
            self.button_rects[tag] = r
            self.draw_text(lbl, nx, 68, (145, 195, 240), self.tiny_font)

        mute_r = pygame.Rect(WIDTH - 48, 12, 34, 20)
        self.button_rects["mute"] = mute_r
        self.draw_text("MUTE" if self.sound.muted else "SFX", mute_r.x, mute_r.y, (255, 120, 120) if self.sound.muted else (130, 220, 165), self.tiny_font)

    def draw_message(self):
        pygame.draw.rect(self.screen, (18, 23, 31), (0, PLAY_BOTTOM, WIDTH, HEIGHT - PLAY_BOTTOM))
        pygame.draw.line(self.screen, (80, 120, 160), (0, PLAY_BOTTOM), (WIDTH, PLAY_BOTTOM), 3)
        self.draw_wrapped_text(self.message, 20, 634, (245, 248, 255), self.small_font, max_width=WIDTH - 40)
        self.draw_text(
            "WASD: Move  SPACE: Dash  E: Inspect/Shop  Q: Potion  K: Skills  I: Bag  V: Bestiary  J: Chronicle  TAB: Map  ESC: Pause",
            20, 696, (155, 175, 200), self.tiny_font, max_width=WIDTH - 40,
        )

    def draw_title(self):
        self.screen.fill((10, 14, 22))
        for y in range(HEIGHT):
            amount = y / HEIGHT
            color = (round(14 + 34 * amount), round(18 + 26 * amount), round(34 + 58 * amount))
            pygame.draw.line(self.screen, color, (0, y), (WIDTH, y))

        castle_col = (18, 24, 38)
        for bx, bw, bh in [(40, 120, 220), (150, 90, 290), (260, 160, 190), (880, 140, 210), (1010, 95, 310), (1110, 130, 240)]:
            pygame.draw.rect(self.screen, castle_col, (bx, HEIGHT - bh, bw, bh))
        pygame.draw.rect(self.screen, (14, 19, 30), (0, HEIGHT - 120, WIDTH, 120))

        for index in range(95):
            x = (index * 137 + 40) % WIDTH
            y = int((index * 83 + 55 - self.animation_time * (12 + (index % 5) * 4)) % HEIGHT)
            pulse = 0.5 + 0.5 * math.sin(self.animation_time * 2.4 + index)
            pygame.draw.circle(self.screen, (150 + round(90 * pulse), 185, 230), (x, y), 1 + round(pulse * 2))

        crown_y = 175 + round(math.sin(self.animation_time * 2.2) * 7)
        glow = pygame.Surface((360, 220), pygame.SRCALPHA)
        pygame.draw.circle(glow, (255, 205, 85, 45), (180, 110), 120)
        self.screen.blit(glow, (WIDTH // 2 - 180, crown_y - 110))

        pygame.draw.polygon(
            self.screen, (255, 208, 85),
            [
                (WIDTH // 2 - 140, crown_y), (WIDTH // 2 - 90, crown_y - 68),
                (WIDTH // 2 - 34, crown_y), (WIDTH // 2, crown_y - 96),
                (WIDTH // 2 + 34, crown_y), (WIDTH // 2 + 90, crown_y - 68),
                (WIDTH // 2 + 140, crown_y),
            ],
        )
        pygame.draw.rect(self.screen, (220, 155, 55), (WIDTH // 2 - 140, crown_y, 280, 42), border_radius=12)
        pygame.draw.circle(self.screen, (95, 215, 255), (WIDTH // 2, crown_y + 20), 10)

        title = self.large_font.render("THE LOST VAULT", True, (255, 222, 125))
        self.screen.blit(title, title.get_rect(center=(WIDTH // 2, 315)))

        subtitle = self.font.render("CROWNBEARER  •  ENHANCED EDITION", True, (175, 215, 245))
        self.screen.blit(subtitle, subtitle.get_rect(center=(WIDTH // 2, 372)))

        mouse = pygame.mouse.get_pos()
        has_save = self.has_save()
        buttons = []
        if has_save:
            buttons.append(("continue", "CONTINUE JOURNEY  [ENTER]", pygame.Rect(WIDTH // 2 - 190, 440, 380, 52)))
            buttons.append(("new_game", "NEW JOURNEY  [N]", pygame.Rect(WIDTH // 2 - 190, 508, 380, 50)))
        else:
            buttons.append(("new_game", "BEGIN JOURNEY  [ENTER]", pygame.Rect(WIDTH // 2 - 190, 455, 380, 56)))

        for tag, label, rect in buttons:
            self.button_rects[tag] = rect
            hovered = rect.collidepoint(mouse)
            pygame.draw.rect(self.screen, (52, 82, 122) if hovered else (30, 44, 66), rect, border_radius=14)
            pygame.draw.rect(self.screen, (255, 215, 100) if hovered else (95, 145, 195), rect, 2, border_radius=14)
            t = self.font.render(label, True, (255, 255, 255))
            self.screen.blit(t, t.get_rect(center=rect.center))

        controls = self.small_font.render(
            "Classes  •  Merchant Shop  •  Secret Treasury  •  Crownburst  •  Bestiary & Achievements",
            True, (165, 188, 210),
        )
        self.screen.blit(controls, controls.get_rect(center=(WIDTH // 2, 625)))

    def draw_class_select(self):
        self.screen.fill((12, 17, 26))
        self.draw_text("CHOOSE YOUR CROWNBEARER LINEAGE", 240, 44, (255, 215, 95), self.title_font)
        self.draw_text("Select a class (1-3 or click) and difficulty, then Embark!", 365, 98, (175, 200, 225), self.small_font)

        mouse = pygame.mouse.get_pos()
        class_keys = ["vanguard", "arcanist", "shadowblade"]
        for idx, cid in enumerate(class_keys):
            c = CLASSES[cid]
            r = pygame.Rect(70 + idx * 392, 145, 360, 325)
            self.button_rects[f"pick_class:{cid}"] = r
            sel = self.selected_class == cid
            hov = r.collidepoint(mouse)
            pygame.draw.rect(self.screen, (34, 48, 70) if sel else ((28, 38, 56) if hov else (20, 27, 40)), r, border_radius=16)
            pygame.draw.rect(self.screen, c["color"] if sel else (75, 105, 140), r, 3 if sel else 2, border_radius=16)

            draw_hero(self.screen, r.centerx, r.y + 115, scale=1.45, facing="down", anim_time=self.animation_time, cape_color=c["cape"], armor_color=c["color"])
            self.draw_text(f"{idx + 1}. {c['name']}", r.x + 22, r.y + 132, c["color"], self.font)
            self.draw_text(c["title"], r.x + 22, r.y + 160, (175, 195, 220), self.tiny_font)
            self.draw_text(f"HP: {c['health']}   MP: {c['focus']}   ATK: {c['attack']}   Gold: {c['gold']}g", r.x + 22, r.y + 186, (255, 255, 255), self.small_font)
            self.draw_wrapped_text(c["description"], r.x + 22, r.y + 216, (215, 225, 238), self.tiny_font, max_width=316)
            self.draw_wrapped_text(c["passive"], r.x + 22, r.y + 272, (255, 220, 120), self.tiny_font, max_width=316)

        self.draw_text("DIFFICULTY:", 70, 502, (165, 200, 235), self.font)
        for idx, did in enumerate(["adventurer", "heroic", "nightmare"]):
            d = DIFFICULTIES[did]
            dr = pygame.Rect(215 + idx * 335, 492, 315, 68)
            self.button_rects[f"pick_diff:{did}"] = dr
            sel = self.selected_difficulty == did
            pygame.draw.rect(self.screen, (44, 62, 86) if sel else (22, 29, 42), dr, border_radius=12)
            pygame.draw.rect(self.screen, (255, 210, 90) if sel else (75, 105, 140), dr, 2, border_radius=12)
            self.draw_text(d["name"], dr.x + 14, dr.y + 10, (255, 220, 110) if sel else (230, 235, 245), self.small_font)
            self.draw_text(d["desc"], dr.x + 14, dr.y + 36, (185, 200, 220), self.tiny_font, max_width=288)

        embark = pygame.Rect(WIDTH // 2 - 170, 592, 340, 54)
        self.button_rects["embark"] = embark
        hov = embark.collidepoint(mouse)
        pygame.draw.rect(self.screen, (58, 98, 142) if hov else (38, 66, 102), embark, border_radius=14)
        pygame.draw.rect(self.screen, (255, 215, 95), embark, 2, border_radius=14)
        et = self.font.render("EMBARK ON JOURNEY [ENTER]", True, (255, 255, 255))
        self.screen.blit(et, et.get_rect(center=embark.center))

        back = pygame.Rect(70, 602, 130, 40)
        self.button_rects["back_title"] = back
        pygame.draw.rect(self.screen, (42, 34, 46), back, border_radius=10)
        pygame.draw.rect(self.screen, (165, 105, 115), back, 2, border_radius=10)
        self.draw_text("Back [ESC]", 86, 612, (255, 230, 230), self.small_font)

    def draw_story(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 205))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(150, 95, 980, 530)
        pygame.draw.rect(self.screen, (24, 31, 44), panel, border_radius=22)
        pygame.draw.rect(self.screen, (110, 155, 195), panel, 3, border_radius=22)

        self.draw_text(self.story_panel["title"], 205, 145, (255, 210, 90), self.title_font, max_width=870)
        pygame.draw.line(self.screen, (75, 105, 145), (205, 206), (1075, 206), 2)
        self.draw_wrapped_text(self.story_panel["text"], 205, 235, (235, 238, 245), self.font, max_width=870)

        btn = pygame.Rect(205, 540, 340, 48)
        self.button_rects["story_continue"] = btn
        hovered = btn.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(self.screen, (52, 84, 122) if hovered else (34, 52, 76), btn, border_radius=12)
        pygame.draw.rect(self.screen, (255, 215, 100) if hovered else (110, 155, 195), btn, 2, border_radius=12)
        self.draw_text("Continue [ENTER / SPACE]", 225, 553, (255, 255, 255), self.font)

    def draw_shop(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 205))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(140, 70, 1000, 580)
        pygame.draw.rect(self.screen, (24, 31, 44), panel, border_radius=20)
        pygame.draw.rect(self.screen, (235, 195, 85), panel, 3, border_radius=20)

        self.draw_text("MERCHANT VANCE'S WARES", 185, 96, (255, 215, 95), self.title_font)
        self.draw_text(f"Your Gold: {self.player['gold']}g", 760, 106, (255, 220, 85), self.font)
        close_btn = pygame.Rect(1005, 100, 92, 36)
        self.button_rects["close_modal"] = close_btn
        pygame.draw.rect(self.screen, (52, 40, 50), close_btn, border_radius=8)
        pygame.draw.rect(self.screen, (180, 110, 120), close_btn, 2, border_radius=8)
        self.draw_text("CLOSE", 1023, 109, (255, 230, 230), self.small_font)

        quip = (
            "\"Gold still shines even in ruined Asteria. Stock up before facing the Wyrm!\""
            if "throne" not in self.defeated_enemies
            else "\"You felled the Ash Wyrm?! Take what you need for the Crown Sanctum!\""
        )
        self.draw_text(quip, 185, 152, (195, 220, 205), self.small_font, max_width=880)

        mouse = pygame.mouse.get_pos()
        for idx, item in enumerate(SHOP_STOCK):
            col_i = idx % 2
            row_i = idx // 2
            r = pygame.Rect(185 + col_i * 468, 188 + row_i * 78, 444, 70)
            self.button_rects[f"shop_buy:{idx}"] = r
            can_buy = self.player["gold"] >= item["price"]
            hov = r.collidepoint(mouse) and can_buy
            pygame.draw.rect(self.screen, (42, 60, 82) if hov else (28, 36, 52), r, border_radius=12)
            pygame.draw.rect(self.screen, (255, 215, 95) if hov else ((90, 130, 170) if can_buy else (70, 72, 82)), r, 2, border_radius=12)
            num = "0" if idx == 9 else str(idx + 1)
            self.draw_text(f"{num}. {item['name']}", r.x + 16, r.y + 8, (255, 255, 255) if can_buy else (140, 145, 155), self.font, max_width=320)
            self.draw_text(f"{item['price']}g", r.right - 66, r.y + 8, (255, 215, 85) if can_buy else (155, 100, 100), self.font)
            self.draw_text(item["desc"], r.x + 16, r.y + 38, (195, 210, 228) if can_buy else (120, 125, 135), self.small_font, max_width=412)

        self.draw_text("Press 1-9 / 0 or Click to Buy  •  ESC to leave", 185, 600, (165, 180, 200), self.small_font)

    def draw_bestiary(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 205))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(120, 80, 1040, 560)
        pygame.draw.rect(self.screen, (22, 29, 42), panel, border_radius=20)
        pygame.draw.rect(self.screen, (110, 145, 185), panel, 3, border_radius=20)

        self.draw_text("MONSTER BESTIARY", 165, 112, (255, 210, 90), self.title_font)
        close_btn = pygame.Rect(1025, 115, 92, 36)
        self.button_rects["close_modal"] = close_btn
        pygame.draw.rect(self.screen, (52, 40, 50), close_btn, border_radius=8)
        pygame.draw.rect(self.screen, (180, 110, 120), close_btn, 2, border_radius=8)
        self.draw_text("CLOSE", 1043, 124, (255, 230, 230), self.small_font)

        keys = list(ENEMIES.keys())
        mouse = pygame.mouse.get_pos()
        self.bestiary_index = max(0, min(self.bestiary_index, len(keys) - 1))
        for idx, rid in enumerate(keys):
            e = ENEMIES[rid]
            seen = rid in self.encountered_enemies or rid in self.defeated_enemies
            col_i = idx % 2
            row_i = idx // 2
            r = pygame.Rect(160 + col_i * 225, 178 + row_i * 46, 214, 40)
            self.button_rects[f"bestiary_pick:{idx}"] = r
            sel = idx == self.bestiary_index
            hov = r.collidepoint(mouse)
            pygame.draw.rect(self.screen, (48, 68, 95) if sel else ((36, 48, 68) if hov else (28, 35, 48)), r, border_radius=8)
            pygame.draw.rect(self.screen, (255, 210, 90) if sel else (75, 100, 135), r, 2, border_radius=8)
            label = e["name"] if seen else "???"
            status = " *" if rid in self.defeated_enemies else ""
            self.draw_text(label + status, r.x + 10, r.y + 10, (255, 255, 255) if seen else (130, 140, 155), self.small_font, max_width=194)

        cur_rid = keys[self.bestiary_index]
        enemy = ENEMIES[cur_rid]
        seen = cur_rid in self.encountered_enemies or cur_rid in self.defeated_enemies
        detail = pygame.Rect(615, 175, 495, 420)
        pygame.draw.rect(self.screen, (28, 36, 52), detail, border_radius=14)
        pygame.draw.rect(self.screen, (90, 125, 165), detail, 2, border_radius=14)

        if seen:
            draw_enemy_sprite(self.screen, enemy, detail.centerx, detail.y + 168, scale=1.7 if enemy.get("boss") else 2.0, anim_time=self.animation_time)
            self.draw_text(enemy["name"] + ("  [BOSS]" if enemy.get("boss") else ""), detail.x + 24, detail.y + 190, (255, 210, 95), self.title_font, max_width=447)
            self.draw_text(f"HP: {enemy['max_health']}   ATK: {enemy['attack']}", detail.x + 24, detail.y + 244, (220, 232, 245), self.small_font)
            self.draw_text(f"Skill: {enemy['skill_name']} ({enemy['skill_damage']} DMG)", detail.x + 24, detail.y + 270, (235, 205, 185), self.small_font, max_width=447)
            self.draw_text(f"Rewards: {enemy['experience']} XP  •  {enemy.get('gold', 20)} Gold", detail.x + 24, detail.y + 296, (255, 220, 110), self.small_font, max_width=447)
            self.draw_wrapped_text(enemy.get("lore", ""), detail.x + 24, detail.y + 332, (205, 215, 230), self.small_font, max_width=447)
        else:
            self.draw_text("Undiscovered Foe", detail.x + 110, detail.y + 165, (150, 165, 185), self.title_font, max_width=400)
            self.draw_text(f"Explore {ROOMS[cur_rid]['name']} to uncover this entry.", detail.x + 24, detail.y + 235, (150, 165, 185), self.small_font, max_width=447)

        self.draw_text("Arrow Keys / Click to browse  (* = slain)  •  V or ESC to close", 165, 602, (165, 180, 200), self.small_font)

    def draw_pause(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 195))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(420, 120, 440, 480)
        pygame.draw.rect(self.screen, (24, 31, 44), panel, border_radius=20)
        pygame.draw.rect(self.screen, (100, 145, 190), panel, 3, border_radius=20)
        self.draw_text("PAUSED", 565, 148, (255, 215, 95), self.title_font)

        mouse = pygame.mouse.get_pos()
        items = [
            ("pause_resume", "Resume Journey [ESC]"),
            ("pause_save", "Save Progress"),
            ("pause_bestiary", "Monster Bestiary [V]"),
            ("pause_journal", "Chronicle & Achievements [J]"),
            ("pause_music", f"Music: {'OFF' if self.sound.music_muted else 'ON'}"),
            ("pause_title", "Save & Return to Title"),
            ("pause_quit", "Save & Quit"),
        ]
        for idx, (tag, lbl) in enumerate(items):
            r = pygame.Rect(465, 214 + idx * 52, 350, 42)
            self.button_rects[tag] = r
            hov = r.collidepoint(mouse)
            pygame.draw.rect(self.screen, (48, 68, 95) if hov else (30, 40, 56), r, border_radius=10)
            pygame.draw.rect(self.screen, (255, 215, 95) if hov else (85, 115, 150), r, 2, border_radius=10)
            t = self.small_font.render(lbl, True, (255, 255, 255))
            self.screen.blit(t, t.get_rect(center=r.center))

    def draw_ability_tree(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 195))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(75, 70, 1130, 580)
        pygame.draw.rect(self.screen, (20, 27, 38), panel, border_radius=20)
        pygame.draw.rect(self.screen, (90, 135, 180), panel, 3, border_radius=20)

        self.draw_text("ABILITY TREE", 120, 100, (255, 210, 90), self.title_font)
        self.draw_text(f"Skill Points: {self.player['skill_points']}", 850, 108, (255, 220, 110), self.font)
        self.draw_text("Click a node or press 1-8 to learn/upgrade. Press K or ESC to close.", 120, 152, (175, 190, 210), self.small_font)

        close_btn = pygame.Rect(1080, 100, 92, 36)
        self.button_rects["close_modal"] = close_btn
        pygame.draw.rect(self.screen, (52, 40, 50), close_btn, border_radius=8)
        pygame.draw.rect(self.screen, (180, 110, 120), close_btn, 2, border_radius=8)
        self.draw_text("CLOSE", 1098, 109, (255, 230, 230), self.small_font)

        node_positions = {sid: (SKILLS[sid]["position"][0] + 100, SKILLS[sid]["position"][1] + 100) for sid in SKILL_ORDER}

        for sid, skill in SKILLS.items():
            prereq = skill["prerequisite"]
            if prereq:
                both = self.player["skills"][prereq] > 0 and self.player["skills"][sid] > 0
                pygame.draw.line(self.screen, (245, 200, 90) if both else (95, 115, 140), node_positions[prereq], node_positions[sid], 5)

        mouse = pygame.mouse.get_pos()
        hovered_sid = None
        for index, sid in enumerate(SKILL_ORDER, start=1):
            skill = SKILLS[sid]
            cx, cy = node_positions[sid]
            level = self.player["skills"][sid]
            node_rect = pygame.Rect(cx - 46, cy - 46, 92, 92)
            self.button_rects[f"skill_node:{sid}"] = node_rect
            is_hov = node_rect.collidepoint(mouse)
            if is_hov:
                hovered_sid = sid

            pygame.draw.circle(self.screen, skill["color"] if level > 0 else (58, 66, 78), (cx, cy), 42)
            pygame.draw.circle(self.screen, (255, 225, 115) if is_hov or self.selected_skill_inspect == sid else (225, 230, 240), (cx, cy), 42, 4 if is_hov else 3)
            draw_skill_icon(self.screen, sid, cx, cy, 40)

            self.draw_text(f"[{index}] {skill['name']}", cx - 59, cy + 46, (255, 255, 255), self.small_font, max_width=118)
            self.draw_text(f"Lv {level}/3  •  {skill['cost']} MP", cx - 59, cy + 66, (175, 210, 240), self.tiny_font, max_width=118)

        inspected = hovered_sid or self.selected_skill_inspect
        skill = SKILLS[inspected]
        level = self.player["skills"][inspected]
        info_box = pygame.Rect(846, 205, 326, 390)
        pygame.draw.rect(self.screen, (28, 37, 52), info_box, border_radius=14)
        pygame.draw.rect(self.screen, skill["color"], info_box, 2, border_radius=14)

        self.draw_text(skill["tag"], 868, 222, (165, 195, 225), self.tiny_font)
        self.draw_text(skill["name"], 868, 244, skill["color"], self.title_font, max_width=282)
        self.draw_wrapped_text(skill["description"], 868, 305, (235, 238, 245), self.small_font, max_width=282)
        self.draw_text(f"Focus Cost: {skill['cost']} MP", 868, 425, (130, 200, 255), self.font)
        self.draw_text(f"Current Level: {level}/3", 868, 460, (255, 255, 255), self.font)
        if skill["prerequisite"]:
            self.draw_text(f"Requires: {SKILLS[skill['prerequisite']]['name']}", 868, 495, (235, 180, 125), self.small_font, max_width=282)

    def draw_inventory(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 205))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(160, 90, 960, 545)
        pygame.draw.rect(self.screen, (24, 31, 44), panel, border_radius=20)
        pygame.draw.rect(self.screen, (90, 135, 180), panel, 3, border_radius=20)

        self.draw_text("INVENTORY & ARSENAL", 200, 112, (255, 210, 90), self.title_font)
        self.draw_text(f"Gold: {self.player['gold']}g", 780, 122, (255, 220, 85), self.font)
        close_btn = pygame.Rect(1000, 114, 92, 36)
        self.button_rects["close_modal"] = close_btn
        pygame.draw.rect(self.screen, (52, 40, 50), close_btn, border_radius=8)
        pygame.draw.rect(self.screen, (180, 110, 120), close_btn, 2, border_radius=8)
        self.draw_text("CLOSE", 1018, 123, (255, 230, 230), self.small_font)

        self.draw_text("COLLECTED WEAPONS (Click or 1-9 to Equip):", 190, 178, (175, 210, 240), self.small_font)
        mouse = pygame.mouse.get_pos()
        for idx, wid in enumerate(self.player["owned_weapons"][:10]):
            w = WEAPONS[wid]
            equipped = self.player["weapon"]["id"] == wid
            col_i = idx % 2
            row_i = idx // 2
            wr = pygame.Rect(190 + col_i * 240, 206 + row_i * 58, 230, 52)
            self.button_rects[f"equip_weapon:{wid}"] = wr
            hov = wr.collidepoint(mouse)
            pygame.draw.rect(self.screen, (46, 68, 95) if equipped else ((38, 50, 68) if hov else (30, 38, 52)), wr, border_radius=10)
            pygame.draw.rect(self.screen, (255, 215, 95) if equipped else (85, 115, 150), wr, 2, border_radius=10)
            tag = " [E]" if equipped else ""
            self.draw_text(f"{idx + 1}. {w['name']} (+{w['damage']}){tag}", wr.x + 8, wr.y + 5, w["color"], self.tiny_font, max_width=214)
            self.draw_text(w["perk"], wr.x + 8, wr.y + 24, (205, 215, 230), self.tiny_font, max_width=214)

        acc_y = 500
        self.draw_text("ACCESSORIES (Click or G to cycle):", 190, acc_y, (175, 210, 240), self.small_font)
        owned_acc = self.player.get("owned_accessories", [])
        if not owned_acc:
            self.draw_text("None collected yet.", 195, acc_y + 26, (150, 165, 185), self.tiny_font)
        for i, aid in enumerate(owned_acc[:8]):
            acc = ACCESSORIES[aid]
            ar = pygame.Rect(190 + (i % 4) * 230, acc_y + 24 + (i // 4) * 33, 222, 30)
            self.button_rects[f"equip_acc:{aid}"] = ar
            eq = self.player.get("accessory") == aid
            hov = ar.collidepoint(mouse)
            pygame.draw.rect(self.screen, (46, 68, 95) if eq else ((38, 50, 68) if hov else (30, 38, 52)), ar, border_radius=8)
            pygame.draw.rect(self.screen, (255, 215, 95) if eq else (85, 115, 150), ar, 2, border_radius=8)
            self.draw_text(acc["name"], ar.x + 8, ar.y + 1, acc["color"], self.tiny_font, max_width=206)
            self.draw_text("EQUIPPED" if eq else "Click to equip", ar.x + 8, ar.y + 15, (255, 225, 130) if eq else (170, 185, 205), self.tiny_font, max_width=206)

        cons = self.player["consumables"]
        self.draw_text("CONSUMABLES & BATTLE ITEMS:", 690, 178, (255, 195, 165), self.small_font)

        pot_btn = pygame.Rect(690, 206, 200, 36)
        self.button_rects["use_potion"] = pot_btn
        pygame.draw.rect(self.screen, (66, 38, 48) if cons.get("potion", 0) > 0 else (38, 38, 46), pot_btn, border_radius=9)
        pygame.draw.rect(self.screen, (225, 100, 120), pot_btn, 2, border_radius=9)
        self.draw_text(f"Potion x{cons.get('potion', 0)} [U]", 704, 215, (255, 240, 245), self.small_font)

        ton_btn = pygame.Rect(900, 206, 200, 36)
        self.button_rects["use_tonic"] = ton_btn
        pygame.draw.rect(self.screen, (36, 52, 74) if cons.get("tonic", 0) > 0 else (38, 38, 46), ton_btn, border_radius=9)
        pygame.draw.rect(self.screen, (95, 175, 245), ton_btn, 2, border_radius=9)
        self.draw_text(f"Tonic x{cons.get('tonic', 0)} [T]", 914, 215, (235, 245, 255), self.small_font)

        lines = [
            f"Firebombs: {cons.get('firebomb', 0)}   •   Frost Flasks: {cons.get('frost_flask', 0)}",
            f"Iron Scrolls: {cons.get('iron_scroll', 0)}   •   Elixirs: {cons.get('elixir', 0)}",
            "Battle items are used from the ITEMS menu in combat.",
        ]
        for i, line in enumerate(lines):
            self.draw_text(line, 690, 252 + i * 24, (220, 225, 235) if i < 2 else (150, 165, 185), self.tiny_font, max_width=410)

        self.draw_text("KEYS & RELICS:", 690, 330, (175, 210, 240), self.font)
        items = self.player["inventory"] or ["Nothing collected yet"]
        for index, item in enumerate(items[:21]):
            col_i = index // 7
            row_i = index % 7
            self.draw_text("• " + item.replace("_", " ").title(), 696 + col_i * 137, 354 + row_i * 21, (255, 240, 185), self.tiny_font, max_width=128)

        self.draw_text("Press I or ESC to close", 690, 606, (165, 180, 200), self.small_font)
        self.draw_text(f"Accessory: {ACCESSORIES[self.player['accessory']]['name'] if self.player.get('accessory') in ACCESSORIES else 'None'}", 190, 606, (190, 220, 250), self.small_font, max_width=470)

    def draw_status(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 205))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(210, 100, 860, 520)
        pygame.draw.rect(self.screen, (24, 31, 44), panel, border_radius=20)
        pygame.draw.rect(self.screen, (90, 135, 180), panel, 3, border_radius=20)

        cls = CLASSES[self.player.get("class_id", "vanguard")]
        diff = DIFFICULTIES[self.player.get("difficulty", "heroic")]
        self.draw_text(f"CROWNBEARER STATUS ({cls['name']})", 255, 135, (255, 210, 90), self.title_font, max_width=640)
        close_btn = pygame.Rect(935, 135, 92, 36)
        self.button_rects["close_modal"] = close_btn
        pygame.draw.rect(self.screen, (52, 40, 50), close_btn, border_radius=8)
        pygame.draw.rect(self.screen, (180, 110, 120), close_btn, 2, border_radius=8)
        self.draw_text("CLOSE", 953, 144, (255, 230, 230), self.small_font)

        crit_pct = round(self.crit_chance() * 100)
        mins = int(self.stats["play_time"] // 60)
        secs = int(self.stats["play_time"] % 60)

        left_lines = [
            f"Level: {self.player['level']}  ({diff['name']})",
            f"Health: {self.player['health']}/{self.player['max_health']}",
            f"Focus (MP): {self.player['focus']}/{self.player['max_focus']}",
            f"Base Attack: {self.player['attack']}",
            f"Weapon: +{self.player['weapon']['damage']} ({self.player['weapon']['name']})",
            f"Critical Chance: {crit_pct}%",
            f"Experience: {self.player['experience']}/{self.player['experience_to_next']}",
        ]
        for idx, line in enumerate(left_lines):
            self.draw_text(line, 255, 205 + idx * 42, (245, 248, 255), self.font)

        right_lines = [
            f"Quest: {self.quest_text()}",
            f"Gold: {self.player['gold']}g  (Earned: {self.stats['gold_earned']}g)",
            f"Rooms Explored: {len(self.visited_rooms)}/{len(ROOMS)}",
            f"Guardians Slain: {len(self.defeated_enemies)}/{len(ENEMIES)}",
            f"Achievements: {len(self.unlocked_achievements)}/{len(ACHIEVEMENTS)}",
            f"Damage Dealt: {self.stats['damage_dealt']}  (Crits: {self.stats['crits']})",
            f"Play Time: {mins:02d}:{secs:02d}",
        ]
        for idx, line in enumerate(right_lines):
            self.draw_text(line, 650, 205 + idx * 42, (200, 225, 250), self.font, max_width=390)

        self.draw_text(f"Class Passive: {cls['passive']}", 255, 515, (255, 220, 120), self.small_font, max_width=780)
        self.draw_text("Press C or ESC to close", 255, 565, (165, 180, 200), self.small_font)

    def draw_journal(self):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 205))
        self.screen.blit(overlay, (0, 0))

        panel = pygame.Rect(140, 85, 1000, 550)
        pygame.draw.rect(self.screen, (24, 31, 44), panel, border_radius=20)
        pygame.draw.rect(self.screen, (90, 135, 180), panel, 3, border_radius=20)

        self.draw_text("ROYAL CHRONICLE & FEATS", 190, 118, (255, 210, 90), self.title_font)
        close_btn = pygame.Rect(1005, 120, 92, 36)
        self.button_rects["close_modal"] = close_btn
        pygame.draw.rect(self.screen, (52, 40, 50), close_btn, border_radius=8)
        pygame.draw.rect(self.screen, (180, 110, 120), close_btn, 2, border_radius=8)
        self.draw_text("CLOSE", 1023, 129, (255, 230, 230), self.small_font)

        # Tabs
        t1 = pygame.Rect(190, 174, 190, 34)
        t2 = pygame.Rect(392, 174, 240, 34)
        self.button_rects["tab_lore"] = t1
        self.button_rects["tab_ach"] = t2
        pygame.draw.rect(self.screen, (52, 78, 110) if self.journal_tab == "lore" else (30, 38, 52), t1, border_radius=8)
        pygame.draw.rect(self.screen, (52, 78, 110) if self.journal_tab == "achievements" else (30, 38, 52), t2, border_radius=8)
        self.draw_text("Lore & Chapters", t1.x + 28, t1.y + 8, (255, 255, 255), self.small_font)
        self.draw_text(f"Achievements ({len(self.unlocked_achievements)}/{len(ACHIEVEMENTS)})", t2.x + 20, t2.y + 8, (255, 220, 110), self.small_font)

        y = 226
        if self.journal_tab == "lore":
            self.draw_text("DISCOVERED LORE INSCRIPTIONS:", 190, y, (145, 210, 250), self.font)
            y += 32
            if not self.discovered_lore:
                self.draw_text("No plaques or journals examined yet.", 200, y, (150, 165, 185), self.small_font)
                y += 32
            else:
                for entry in self.discovered_lore[-3:]:
                    lines = self.wrap_lines(entry["text"], self.tiny_font, 860)
                    needed = 22 + len(lines) * self.tiny_font.get_linesize() + 8
                    if y + needed > 560:
                        break
                    self.draw_text(entry["title"], 200, y, (255, 220, 115), self.small_font)
                    y += 20
                    self.draw_wrapped_text(entry["text"], 215, y, (225, 230, 240), self.tiny_font, max_width=860)
                    y += needed - 20
            y += 4
            if y + 54 < 590:
                self.draw_text("CHAPTERS EXPERIENCED:", 190, y, (145, 210, 250), self.font)
                y += 28
                for k in [k for k in STORY if k in self.seen_stories][-4:]:
                    if y + 25 > 588:
                        break
                    self.draw_text(f"• {STORY[k]['title']}", 200, y, (235, 240, 248), self.small_font)
                    y += 25
        else:
            for idx, ach in enumerate(ACHIEVEMENTS):
                col_i = idx % 3
                row_i = idx // 3
                r = pygame.Rect(190 + col_i * 318, 220 + row_i * 61, 306, 54)
                done = ach["id"] in self.unlocked_achievements
                pygame.draw.rect(self.screen, (42, 58, 78) if done else (26, 32, 44), r, border_radius=10)
                pygame.draw.rect(self.screen, (255, 210, 90) if done else (65, 78, 98), r, 2, border_radius=10)
                if done:
                    pygame.draw.circle(self.screen, (255, 215, 90), (r.x + 15, r.y + 15), 5)
                else:
                    pygame.draw.circle(self.screen, (120, 132, 150), (r.x + 15, r.y + 15), 5, 2)
                self.draw_text(ach["name"], r.x + 26, r.y + 5, (255, 220, 100) if done else (150, 165, 185), self.small_font, max_width=270)
                self.draw_text(ach["desc"], r.x + 10, r.y + 27, (225, 232, 242) if done else (120, 130, 145), self.tiny_font, max_width=286)

        self.draw_text("TAB: Switch Tab  •  J or ESC: Close", 190, 594, (165, 180, 200), self.small_font)

    def draw_battle(self, sx=0, sy=0):
        b = self.battle
        enemy = b["enemy"]

        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((6, 9, 15, 215))
        self.screen.blit(overlay, (0, 0))

        stage = pygame.Rect(90 + sx, 50 + sy, 1100, 620)
        pygame.draw.rect(self.screen, (20, 26, 38), stage, border_radius=20)
        pygame.draw.rect(self.screen, (95, 135, 180), stage, 3, border_radius=20)

        arena = pygame.Rect(stage.x + 18, stage.y + 18, stage.width - 36, 330)
        room_col = ROOMS[self.current_room]["color"]
        pygame.draw.rect(self.screen, tuple(max(14, c - 18) for c in room_col), arena, border_radius=14)
        pygame.draw.ellipse(self.screen, tuple(min(255, c + 12) for c in room_col), (arena.x + 70, arena.bottom - 95, 360, 66))
        pygame.draw.ellipse(self.screen, tuple(min(255, c + 12) for c in room_col), (arena.right - 430, arena.bottom - 95, 360, 66))
        pygame.draw.rect(self.screen, (75, 105, 140), arena, 2, border_radius=14)

        cls = CLASSES[self.player.get("class_id", "vanguard")]
        draw_hero(
            self.screen,
            round(345 + b["hero_offset_x"] + sx),
            round(arena.bottom - 38 + sy),
            scale=2.25,
            facing="right",
            moving=False,
            walk_cycle=0.0,
            weapon_id=self.player["weapon"]["id"],
            anim_time=self.animation_time,
            flash=b["hero_flash"],
            shield=b["shield"],
            cape_color=cls["cape"],
            armor_color=cls["color"],
        )

        e_scale = 1.5 if enemy.get("boss") else 1.95
        draw_enemy_sprite(
            self.screen,
            enemy,
            round(925 + b["enemy_offset_x"] + sx),
            round(arena.bottom - 38 + sy),
            scale=e_scale,
            anim_time=self.animation_time,
            flash=b["enemy_flash"],
            enraged=b["enraged"],
        )

        # Particle bursts
        for p in b["particles"]:
            alpha = max(0, min(255, int(255 * p["life"] / 0.5)))
            ps = pygame.Surface((p["size"] * 2, p["size"] * 2), pygame.SRCALPHA)
            pygame.draw.circle(ps, (*p["color"], alpha), (p["size"], p["size"]), p["size"])
            self.screen.blit(ps, (round(p["x"] - p["size"]), round(p["y"] - p["size"])))

        for v in b["vfx"]:
            progress = 1.0 - (v["life"] / v["max_life"])
            alpha = int(235 * (1.0 - progress))
            vs = pygame.Surface((240, 240), pygame.SRCALPHA)
            vc = (*v["color"], alpha)
            if v["kind"] in ("slash", "whirlwind", "shadow"):
                pygame.draw.line(vs, vc, (30, 190 - int(progress * 130)), (210, 40 + int(progress * 90)), 9)
                pygame.draw.circle(vs, (*v["color"], alpha // 2), (120, 120), int(30 + progress * 75), 4)
            elif v["kind"] == "crownburst":
                pygame.draw.circle(vs, vc, (120, 120), int(25 + progress * 95), 8)
                pygame.draw.circle(vs, (255, 250, 210, alpha), (120, 120), int(12 + progress * 55))
            elif v["kind"] == "fire":
                for k in range(5):
                    r = int(18 + progress * 45)
                    pygame.draw.circle(vs, vc, (120 + (k - 2) * 18, 120 - int(progress * 25)), max(4, r - k * 4))
            elif v["kind"] in ("heal", "shield"):
                pygame.draw.circle(vs, vc, (120, 120), int(35 + progress * 65), 5)
            else:
                pygame.draw.line(vs, vc, (45, 45), (195, 195), 8)
                pygame.draw.line(vs, vc, (195, 45), (45, 195), 8)
            self.screen.blit(vs, (v["x"] - 120, v["y"] - 120))

        for p in b["popups"]:
            alpha = int(255 * min(1.0, p["life"] / 0.45))
            fnt = self.title_font if p["big"] else self.font
            surf = fnt.render(p["text"], True, p["color"])
            surf.set_alpha(alpha)
            self.screen.blit(surf, surf.get_rect(center=(round(p["x"]), round(p["y"]))))

        # Hero Status Card
        self.draw_text(f"{cls['name']}  •  Lv.{self.player['level']}", arena.x + 22, arena.y + 14, (130, 200, 255), self.font)
        self.draw_health_bar(arena.x + 22, arena.y + 44, 260, 19, self.player["health"], self.player["max_health"], (65, 195, 95))
        self.draw_text(f"HP {self.player['health']}/{self.player['max_health']}", arena.x + 30, arena.y + 45, (255, 255, 255), self.tiny_font)
        self.draw_health_bar(arena.x + 22, arena.y + 68, 260, 16, self.player["focus"], self.player["max_focus"], (70, 148, 245))
        self.draw_text(f"MP {self.player['focus']}/{self.player['max_focus']}", arena.x + 30, arena.y + 68, (255, 255, 255), self.tiny_font)
        self.draw_health_bar(arena.x + 22, arena.y + 90, 260, 14, b["crown_charge"], 100, (255, 205, 70))
        self.draw_text(f"CROWN CHARGE: {b['crown_charge']}%", arena.x + 30, arena.y + 90, (25, 22, 16) if b["crown_charge"] >= 60 else (245, 235, 185), self.tiny_font)

        buffs = []
        if b["shield"] > 0:
            buffs.append(f"Shield:{b['shield']}")
        if b["guard"] > 0:
            buffs.append(f"Guard:{b['guard']}")
        if b["regen"] > 0:
            buffs.append(f"Regen:{b['regen']}")
        if b["dodged"]:
            buffs.append("Evade")
        if b["next_crit"]:
            buffs.append("NextCrit")
        if b["hero_burn"] > 0:
            buffs.append(f"Burn({b['hero_burn']})")
        if b["hero_weak"] > 0:
            buffs.append(f"Weak({b['hero_weak']})")
        if b["hero_poison"] > 0:
            buffs.append(f"Poison({b['hero_poison']})")
        if buffs:
            self.draw_text(" | ".join(buffs), arena.x + 22, arena.y + 110, (135, 235, 230), self.tiny_font)

        ename = enemy["name"] + (" [ENRAGED]" if b["enraged"] else "")
        self.draw_text(ename, arena.right - 310, arena.y + 16, (255, 210, 95), self.font, max_width=290)
        self.draw_health_bar(arena.right - 310, arena.y + 46, 288, 20, enemy["health"], enemy["max_health"], (225, 75, 75))
        self.draw_text(f"HP {max(0, enemy['health'])}/{enemy['max_health']}", arena.right - 302, arena.y + 47, (255, 255, 255), self.tiny_font)

        # Intent and enemy debuffs sit in the free space between the two cards,
        # so they never cover the combat sprites.
        center_x = arena.x + 322
        if b["intent"]:
            ic = (255, 230, 110) if b["intent"]["kind"] == "stunned" else ((255, 120, 80) if b["intent"]["kind"] == "skill" else (235, 195, 175))
            self.draw_text("INTENT: " + b["intent"]["label"], center_x, arena.y + 14, ic, self.small_font, max_width=420)

        ebuffs = []
        if b["enemy_burn"] > 0:
            ebuffs.append(f"Burn({b['enemy_burn']})")
        if b["enemy_vuln"] > 0:
            ebuffs.append(f"Vuln({b['enemy_vuln']})")
        if b["enemy_stun"] > 0:
            ebuffs.append("STUNNED")
        if b["enemy_chill"] > 0:
            ebuffs.append(f"Chill({b['enemy_chill']})")
        if ebuffs:
            self.draw_text("FOE: " + " | ".join(ebuffs), center_x, arena.y + 40, (255, 175, 105), self.small_font, max_width=420)

        log_rect = pygame.Rect(stage.x + 18, arena.bottom + 14, stage.width - 36, 56)
        pygame.draw.rect(self.screen, (15, 20, 30), log_rect, border_radius=10)
        pygame.draw.rect(self.screen, (65, 95, 130), log_rect, 2, border_radius=10)
        self.draw_wrapped_text(b["message"], log_rect.x + 16, log_rect.y + 10, (245, 248, 255), self.font, max_width=log_rect.width - 32)

        mouse = pygame.mouse.get_pos()
        action_y = log_rect.bottom + 14
        if b["phase"] == "skill":
            unlocked = [s for s in SKILL_ORDER if self.player["skills"][s] > 0]
            for idx, sid in enumerate(unlocked[:8]):
                sk = SKILLS[sid]
                lv = self.player["skills"][sid]
                r = pygame.Rect(stage.x + 22 + (idx % 4) * 264, action_y + (idx // 4) * 72, 252, 62)
                can_cast = self.player["focus"] >= sk["cost"] and b["anim_state"] == "menu"
                self.button_rects[f"battle_use_skill:{sid}"] = r
                hov = r.collidepoint(mouse) and can_cast
                pygame.draw.rect(self.screen, (42, 62, 88) if hov else ((28, 38, 54) if can_cast else (24, 26, 34)), r, border_radius=10)
                pygame.draw.rect(self.screen, sk["color"] if can_cast else (80, 82, 92), r, 2, border_radius=10)
                self.draw_text(f"{idx + 1}. {sk['name']}", r.x + 10, r.y + 7, sk["color"] if can_cast else (130, 135, 145), self.small_font, max_width=176)
                self.draw_text(f"Lv{lv} • {sk['cost']} MP", r.x + 10, r.y + 34, (150, 210, 250) if can_cast else (120, 125, 135), self.tiny_font)
                self.draw_text(sk["tag"], r.right - 76, r.y + 34, (185, 200, 220), self.tiny_font, max_width=68)

            back_r = pygame.Rect(stage.x + 22, stage.bottom - 42, 150, 32)
            self.button_rects["battle_back"] = back_r
            pygame.draw.rect(self.screen, (48, 38, 48), back_r, border_radius=8)
            pygame.draw.rect(self.screen, (170, 110, 120), back_r, 2, border_radius=8)
            self.draw_text("ESC: Back", back_r.x + 28, back_r.y + 7, (255, 235, 235), self.small_font)

        elif b["phase"] == "items":
            cids = ["potion", "tonic", "firebomb", "frost_flask", "iron_scroll", "elixir"]
            for idx, cid in enumerate(cids):
                info = CONSUMABLES[cid]
                cnt = self.player["consumables"].get(cid, 0)
                r = pygame.Rect(stage.x + 22 + (idx % 3) * 348, action_y + (idx // 3) * 72, 336, 62)
                usable = cnt > 0 and b["anim_state"] == "menu"
                self.button_rects[f"battle_use_item:{cid}"] = r
                hov = r.collidepoint(mouse) and usable
                pygame.draw.rect(self.screen, (44, 62, 86) if hov else ((28, 38, 52) if usable else (22, 24, 30)), r, border_radius=10)
                pygame.draw.rect(self.screen, info["color"] if usable else (70, 72, 82), r, 2, border_radius=10)
                self.draw_text(f"{idx + 1}. {info['name']} (x{cnt})", r.x + 12, r.y + 7, info["color"] if usable else (130, 135, 145), self.small_font, max_width=312)
                self.draw_text(info["desc"], r.x + 12, r.y + 35, (215, 225, 238) if usable else (110, 115, 125), self.tiny_font, max_width=312)

            back_r = pygame.Rect(stage.x + 22, stage.bottom - 42, 150, 32)
            self.button_rects["battle_back"] = back_r
            pygame.draw.rect(self.screen, (48, 38, 48), back_r, border_radius=8)
            pygame.draw.rect(self.screen, (170, 110, 120), back_r, 2, border_radius=8)
            self.draw_text("ESC: Back", back_r.x + 28, back_r.y + 7, (255, 235, 235), self.small_font)

        else:
            total_items = sum(self.player["consumables"].values())
            cards = [
                ("battle_attack", "1. ATTACK", f"Deal {self.player['attack'] + self.player['weapon']['damage']} DMG  (+15 MP)", (245, 130, 85)),
                ("battle_skill", "2. SKILLS", "Cast learned abilities with Focus", (125, 195, 255)),
                ("battle_defend", "3. DEFEND", "50% DMG Taken, +6 Shield, +25 MP", (125, 230, 200)),
                ("battle_items", f"4. ITEMS ({total_items})", "Potions, Tonics, Firebombs & Scrolls", (235, 125, 150)),
            ]
            for idx, (tag, title, sub, col) in enumerate(cards):
                r = pygame.Rect(stage.x + 22 + (idx % 2) * 536, action_y + (idx // 2) * 74, 520, 64)
                self.button_rects[tag] = r
                hov = r.collidepoint(mouse) and b["anim_state"] == "menu"
                pygame.draw.rect(self.screen, (44, 62, 86) if hov else (28, 38, 52), r, border_radius=12)
                pygame.draw.rect(self.screen, col if hov else (75, 108, 145), r, 2, border_radius=12)
                self.draw_text(title, r.x + 18, r.y + 10, col, self.font)
                self.draw_text(sub, r.x + 18, r.y + 37, (220, 230, 240), self.small_font)

            if b["crown_charge"] >= 100:
                cr = pygame.Rect(stage.x + 22, action_y + 150, 1056, 36)
                self.button_rects["battle_crownburst"] = cr
                hov = cr.collidepoint(mouse) and b["anim_state"] == "menu"
                pygame.draw.rect(self.screen, (110, 82, 24) if hov else (72, 54, 18), cr, border_radius=10)
                pygame.draw.rect(self.screen, (255, 225, 95), cr, 2, border_radius=10)
                ct = self.font.render("5 / SPACE: UNLEASH CROWNBURST! (Massive Radiant DMG + Heal + Stun)", True, (255, 235, 130))
                self.screen.blit(ct, ct.get_rect(center=cr.center))

    def draw_end_screen(self, title, instruction, won=False):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((12, 16, 26, 222) if not won else (18, 22, 34, 210))
        self.screen.blit(overlay, (0, 0))

        if won:
            for c in self.victory_confetti:
                pygame.draw.rect(self.screen, c["color"], (round(c["x"]), round(c["y"]), c["size"], c["size"]))

        panel = pygame.Rect(190, 110, 900, 500)
        pygame.draw.rect(self.screen, (24, 32, 46), panel, border_radius=22)
        pygame.draw.rect(self.screen, (255, 210, 95) if won else (210, 85, 85), panel, 3, border_radius=22)

        self.draw_text(title, 240, 148, (255, 215, 95) if won else (245, 105, 105), self.title_font, max_width=800)

        mins = int(self.stats["play_time"] // 60)
        secs = int(self.stats["play_time"] % 60)
        rank = "S" if (won and self.stats["play_time"] < 480 and len(self.defeated_enemies) >= 8) else ("A" if won else "C")

        cls = CLASSES[self.player.get("class_id", "vanguard")]
        diff = DIFFICULTIES[self.player.get("difficulty", "heroic")]
        summary = [
            f"Lineage: {cls['name']} ({diff['name']})   •   Level: {self.player['level']}   •   Weapon: {self.player['weapon']['name']}",
            f"Guardians Slain: {len(self.defeated_enemies)}/{len(ENEMIES)}   •   Rooms: {len(self.visited_rooms)}/{len(ROOMS)}   •   Achievements: {len(self.unlocked_achievements)}/{len(ACHIEVEMENTS)}",
            f"Total Damage: {self.stats['damage_dealt']}   •   Crits: {self.stats['crits']}   •   Chests: {self.stats['chests_opened']}   •   Gold: {self.stats['gold_earned']}g",
            f"Journey Time: {mins:02d}:{secs:02d}   •   Final Rank: {rank}",
        ]
        for idx, line in enumerate(summary):
            self.draw_text(line, 240, 232 + idx * 46, (235, 240, 248), self.font, max_width=800)

        btn = pygame.Rect(240, 485, 340, 52)
        self.button_rects["restart"] = btn
        hov = btn.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(self.screen, (52, 84, 122) if hov else (34, 52, 76), btn, border_radius=12)
        pygame.draw.rect(self.screen, (255, 215, 100), btn, 2, border_radius=12)
        self.draw_text(instruction, 260, 500, (255, 255, 255), self.font)
        self.draw_text("ESC to quit", 620, 500, (175, 188, 205), self.font)

    def draw_health_bar(self, x, y, width, height, current, maximum, color):
        pygame.draw.rect(self.screen, (42, 46, 58), (x, y, width, height), border_radius=4)
        ratio = max(0.0, min(1.0, current / max(1, maximum)))
        if ratio > 0:
            pygame.draw.rect(self.screen, color, (x, y, max(4, round(width * ratio)), height), border_radius=4)
        pygame.draw.rect(self.screen, (205, 215, 228), (x, y, width, height), 2, border_radius=4)

    def draw_text(self, text, x, y, color, font, max_width=None):
        text = str(text)
        surface = font.render(text, True, color)
        if max_width is not None and surface.get_width() > max_width:
            scale = max_width / surface.get_width()
            surface = pygame.transform.smoothscale(
                surface,
                (max(1, round(surface.get_width() * scale)), max(1, round(surface.get_height() * scale))),
            )
        self.screen.blit(surface, (x, y))

    def wrap_lines(self, text, font, max_width):
        words = str(text).split()
        lines = []
        current_line = ""
        for word in words:
            candidate = word if not current_line else current_line + " " + word
            if font.size(candidate)[0] <= max_width:
                current_line = candidate
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        return lines

    def draw_wrapped_text(self, text, x, y, color, font, max_width):
        lines = self.wrap_lines(text, font, max_width)
        line_height = font.get_linesize()
        for idx, line in enumerate(lines):
            self.draw_text(line, x, y + idx * line_height, color, font, max_width=max_width)


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
