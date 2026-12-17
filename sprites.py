import math
import random

import pygame

from game_data import HEIGHT, PLAY_BOTTOM, PLAY_TOP, WIDTH, scale_rect


def _clamp_color(r, g, b):
    return (max(0, min(255, int(r))), max(0, min(255, int(g))), max(0, min(255, int(b))))


def _tint(color, delta):
    return _clamp_color(color[0] + delta, color[1] + delta, color[2] + delta)


def build_room_surface(room_id, room_data):
    """Pre-render rich tiled floor, walls, architectural props, and vignette for a room."""
    surf = pygame.Surface((WIDTH, PLAY_BOTTOM - PLAY_TOP))
    w, h = surf.get_size()
    base = room_data["color"]
    style = room_data.get("floor_style", "stone_slate")
    rng = random.Random(hash(room_id) & 0xFFFFFFFF)

    # 1. Vertical atmospheric gradient base
    top_c = _tint(base, 14)
    bot_c = _tint(base, -20)
    for y in range(h):
        t = y / max(1, h - 1)
        c = _clamp_color(
            top_c[0] * (1 - t) + bot_c[0] * t,
            top_c[1] * (1 - t) + bot_c[1] * t,
            top_c[2] * (1 - t) + bot_c[2] * t,
        )
        pygame.draw.line(surf, c, (0, y), (w, y))

    # 2. Procedural floor pattern
    tile_w, tile_h = 64, 48
    if style == "wood":
        plank_h = 26
        for row, py in enumerate(range(16, h - 16, plank_h)):
            offset = (row % 2) * 55
            for px in range(-offset, w, 120):
                tone = rng.randint(-9, 9)
                plank_c = _tint(base, tone - 4)
                rect = pygame.Rect(px + 2, py + 1, 116, plank_h - 2)
                pygame.draw.rect(surf, plank_c, rect, border_radius=3)
                pygame.draw.rect(surf, _tint(base, -22), rect, 1, border_radius=3)
    elif style == "moss":
        for py in range(18, h - 18, tile_h):
            for px in range(24, w - 24, tile_w):
                tone = rng.randint(-12, 10)
                tc = _tint(base, tone - 6)
                rect = pygame.Rect(px + 2, py + 2, tile_w - 4, tile_h - 4)
                pygame.draw.rect(surf, tc, rect, border_radius=10)
                if rng.random() < 0.35:
                    pygame.draw.circle(
                        surf,
                        (46, 108, 68),
                        (px + rng.randint(12, 50), py + rng.randint(10, 36)),
                        rng.randint(4, 9),
                    )
    elif style == "astral":
        for py in range(18, h - 18, tile_h):
            for px in range(24, w - 24, tile_w):
                checker = ((px // tile_w) + (py // tile_h)) % 2 == 0
                tc = _tint(base, 8 if checker else -10)
                rect = pygame.Rect(px + 1, py + 1, tile_w - 2, tile_h - 2)
                pygame.draw.rect(surf, tc, rect, border_radius=4)
                pygame.draw.rect(surf, (95, 75, 140), rect, 1, border_radius=4)
    else:
        for row, py in enumerate(range(18, h - 18, tile_h)):
            stagger = (row % 2) * (tile_w // 2) if style in ("cobble", "crypt") else 0
            for px in range(18 - stagger, w - 18, tile_w):
                tone = rng.randint(-10, 8)
                tc = _tint(base, tone - 5)
                rect = pygame.Rect(px + 2, py + 2, tile_w - 4, tile_h - 4)
                pygame.draw.rect(surf, tc, rect, border_radius=5)
                pygame.draw.line(surf, _tint(base, 12), (rect.left + 4, rect.top + 2), (rect.right - 4, rect.top + 2), 1)
                pygame.draw.rect(surf, _tint(base, -24), rect, 1, border_radius=5)

    # 3. Stone room border walls
    wall_c = _tint(base, -28)
    trim_c = _tint(base, 18)
    pygame.draw.rect(surf, wall_c, (0, 0, w, 20))
    pygame.draw.rect(surf, wall_c, (0, h - 20, w, 20))
    pygame.draw.rect(surf, wall_c, (0, 0, 26, h))
    pygame.draw.rect(surf, wall_c, (w - 26, 0, 26, h))
    pygame.draw.rect(surf, trim_c, (24, 18, w - 48, h - 36), 2, border_radius=4)

    # 4. Room-specific architectural props
    decor = room_data["decor"]
    if decor == "ruins":
        # Carpet runner toward courtyard gate
        pygame.draw.rect(surf, (88, 38, 44), (w // 2 - 58, 22, 116, h - 44), border_radius=6)
        pygame.draw.rect(surf, (175, 138, 65), (w // 2 - 54, 26, 108, h - 52), 2, border_radius=5)
        for cx in (120, w - 120):
            pygame.draw.circle(surf, _tint(base, -18), (cx, 120), 28)

    elif decor == "courtyard":
        # Central stone plaza ring
        cx, cy = w // 2, h // 2 - 10
        pygame.draw.circle(surf, _tint(base, -14), (cx, cy), 145)
        pygame.draw.circle(surf, _tint(base, 14), (cx, cy), 145, 3)
        pygame.draw.circle(surf, _tint(base, 8), (cx, cy), 108, 2)
        # Path runners to 4 exits
        pygame.draw.rect(surf, _tint(base, 6), (cx - 44, 22, 88, h - 44), 2)
        pygame.draw.rect(surf, _tint(base, 6), (26, cy - 34, w - 52, 68), 2)

    elif decor == "library":
        # Red scholar rug
        pygame.draw.rect(surf, (96, 36, 52), (w // 2 - 190, 95, 380, h - 190), border_radius=12)
        pygame.draw.rect(surf, (205, 165, 78), (w // 2 - 182, 103, 364, h - 206), 2, border_radius=10)
        # Top wall decorative bookshelves
        for bx in (260, 460, 660, 860):
            pygame.draw.rect(surf, (52, 34, 28), (bx, 24, 140, 56), border_radius=5)
            for s_idx in range(2):
                sy = 30 + s_idx * 24
                pygame.draw.rect(surf, (98, 64, 42), (bx + 6, sy + 16, 128, 4))
                for b_x in range(bx + 10, bx + 126, 12):
                    book_c = rng.choice([(175, 55, 65), (65, 130, 185), (195, 155, 65), (75, 155, 95), (155, 95, 175)])
                    pygame.draw.rect(surf, book_c, (b_x, sy, 9, 16), border_radius=1)

    elif decor == "armory":
        # Steel runner & wall weapon displays
        pygame.draw.rect(surf, (58, 64, 74), (160, h // 2 - 44, w - 320, 88), border_radius=8)
        pygame.draw.rect(surf, (150, 165, 180), (160, h // 2 - 44, w - 320, 88), 2, border_radius=8)
        for rx in (300, 520, 740, 960):
            pygame.draw.rect(surf, (78, 52, 34), (rx - 30, 26, 60, 14), border_radius=3)
            pygame.draw.line(surf, (195, 205, 220), (rx - 14, 34), (rx - 14, 72), 4)
            pygame.draw.line(surf, (195, 205, 220), (rx + 14, 34), (rx + 14, 72), 4)
            pygame.draw.circle(surf, (145, 155, 170), (rx, 52), 14, 3)

    elif decor == "forest":
        # Ancient mossy canopy silhouettes along corners
        for tx, ty, rad in [(95, 70, 56), (1185, 70, 56), (95, h - 70, 54), (1185, h - 70, 54), (340, 55, 42), (940, 55, 42)]:
            pygame.draw.circle(surf, (24, 58, 38), (tx, ty), rad)
            pygame.draw.circle(surf, (38, 92, 58), (tx - 6, ty - 6), rad - 12)

    elif decor == "shrine":
        cx, cy = w // 2, h // 2
        pygame.draw.circle(surf, (58, 115, 145), (cx, cy), 160, 4)
        pygame.draw.circle(surf, (95, 195, 225), (cx, cy), 115, 2)
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            x1 = cx + math.cos(rad) * 115
            y1 = cy + math.sin(rad) * 115
            x2 = cx + math.cos(rad) * 160
            y2 = cy + math.sin(rad) * 160
            pygame.draw.line(surf, (95, 195, 225), (x1, y1), (x2, y2), 2)

    elif decor == "crypt":
        for sx in (310, 970):
            pygame.draw.rect(surf, (70, 68, 82), (sx - 35, 36, 70, 42), border_radius=8)
            pygame.draw.rect(surf, (125, 122, 140), (sx - 35, 36, 70, 42), 2, border_radius=8)
        pygame.draw.rect(surf, (46, 42, 58), (w // 2 - 52, 24, 104, h - 48), border_radius=4)

    elif decor == "throne":
        # Red royal carpet & ember fissures
        pygame.draw.rect(surf, (108, 28, 32), (w // 2 - 64, 24, 128, h - 48), border_radius=4)
        pygame.draw.rect(surf, (225, 165, 65), (w // 2 - 60, 28, 120, h - 56), 2, border_radius=4)
        # Throne dais behind boss
        pygame.draw.rect(surf, (62, 34, 34), (w // 2 - 96, 65, 192, 95), border_radius=14)
        pygame.draw.rect(surf, (215, 130, 55), (w // 2 - 96, 65, 192, 95), 3, border_radius=14)
        for _ in range(10):
            fx = rng.randint(90, w - 90)
            fy = rng.randint(90, h - 90)
            pygame.draw.line(surf, (195, 72, 35), (fx, fy), (fx + rng.randint(-28, 28), fy + rng.randint(-20, 20)), 2)

    elif decor == "observatory":
        cx, cy = w // 2, h // 2
        pygame.draw.circle(surf, (62, 86, 145), (cx, cy), 185, 3)
        pygame.draw.circle(surf, (135, 185, 245), (cx, cy), 125, 2)
        for _ in range(42):
            sx, sy = rng.randint(40, w - 40), rng.randint(35, h - 35)
            pygame.draw.circle(surf, (215, 235, 255), (sx, sy), rng.choice((1, 1, 2)))

    elif decor == "forge":
        # Lava channels & anvil dais
        for lx in (90, w - 125):
            pygame.draw.rect(surf, (185, 58, 28), (lx, 32, 35, h - 64), border_radius=8)
            pygame.draw.rect(surf, (255, 165, 65), (lx + 9, 36, 17, h - 72), border_radius=6)
        pygame.draw.rect(surf, (58, 52, 56), (w // 2 - 80, 75, 160, 72), border_radius=10)
        pygame.draw.rect(surf, (235, 140, 65), (w // 2 - 80, 75, 160, 72), 2, border_radius=10)

    elif decor == "hollow":
        for tx, ty, rad in [(110, 75, 52), (1170, 75, 52), (110, h - 75, 52), (1170, h - 75, 52)]:
            pygame.draw.circle(surf, (22, 48, 36), (tx, ty), rad)
            pygame.draw.circle(surf, (65, 145, 90), (tx, ty), rad - 16, 2)
        for _ in range(18):
            pygame.draw.circle(surf, (95, 215, 130), (rng.randint(80, w - 80), rng.randint(60, h - 60)), rng.randint(3, 6))

    elif decor == "garden":
        cx, cy = w // 2, h // 2
        pygame.draw.circle(surf, (64, 108, 128), (cx, cy), 165, 3)
        for _ in range(28):
            fx, fy = rng.randint(70, w - 70), rng.randint(55, h - 55)
            pygame.draw.circle(surf, rng.choice([(175, 215, 255), (215, 195, 255), (145, 235, 220)]), (fx, fy), 4)

    elif decor == "vault":
        # Gilded treasury carpet & piles of scattered gold coins
        pygame.draw.rect(surf, (118, 42, 42), (w // 2 - 70, 26, 140, h - 52), border_radius=6)
        pygame.draw.rect(surf, (235, 195, 75), (w // 2 - 66, 30, 132, h - 60), 2, border_radius=6)
        for _ in range(36):
            gx = rng.randint(80, w - 80)
            gy = rng.randint(60, h - 60)
            pygame.draw.circle(surf, (235, 190, 65), (gx, gy), rng.randint(3, 6))
            pygame.draw.circle(surf, (255, 235, 135), (gx - 1, gy - 1), 2)

    elif decor == "sanctum":
        cx, cy = w // 2, h // 2
        pygame.draw.circle(surf, (115, 80, 175), (cx, cy), 195, 5)
        pygame.draw.circle(surf, (215, 175, 255), (cx, cy), 145, 2)
        pygame.draw.circle(surf, (255, 210, 110), (cx, cy), 85, 2)
        pts = []
        for i in range(6):
            a = math.radians(i * 60 - 90)
            pts.append((cx + math.cos(a) * 145, cy + math.sin(a) * 145))
        pygame.draw.polygon(surf, (150, 110, 215), pts, 2)

    elif decor == "camp":
        # Wagon tracks, lantern posts and a market awning
        for tx in (240, 600, 900):
            pygame.draw.rect(surf, (64, 46, 34), (tx - 4, 120, 8, 90), border_radius=3)
            pygame.draw.circle(surf, (255, 200, 90), (tx, 112), 11)
            pygame.draw.circle(surf, (255, 240, 175), (tx, 112), 5)
        pygame.draw.rect(surf, (118, 52, 46), (w // 2 - 150, 30, 300, 48), border_radius=8)
        for sx in range(w // 2 - 140, w // 2 + 140, 40):
            pygame.draw.rect(surf, (225, 205, 175), (sx, 30, 20, 48))
        for _ in range(14):
            px, py = rng.randint(120, w - 120), rng.randint(110, h - 70)
            pygame.draw.ellipse(surf, (54, 42, 32), (px, py, 46, 10))
            pygame.draw.line(surf, (92, 72, 52), (px + 6, py + 5), (px + 40, py + 5), 2)

    elif decor == "barrows":
        # Burial mounds and cold rune stones
        for mx, my, mr in [(170, 130, 62), (1110, 130, 62), (640, 92, 46)]:
            pygame.draw.ellipse(surf, (40, 44, 54), (mx - mr, my - mr // 2, mr * 2, mr))
            pygame.draw.ellipse(surf, (95, 104, 122), (mx - mr, my - mr // 2, mr * 2, mr), 2)
        for rx in (360, 920):
            pygame.draw.rect(surf, (70, 76, 92), (rx - 14, 120, 28, 74), border_radius=4)
            pygame.draw.rect(surf, (140, 150, 175), (rx - 14, 120, 28, 74), 2, border_radius=4)
            pygame.draw.line(surf, (125, 235, 255), (rx, 134), (rx, 180), 3)
        for _ in range(22):
            fx, fy = rng.randint(70, w - 70), rng.randint(60, h - 60)
            pygame.draw.circle(surf, (130, 170, 185), (fx, fy), rng.choice((1, 2, 2)))

    elif decor == "caverns":
        # Ice pillars, frozen cracks and drifting snow dust
        for ix in (110, 350, 930, 1170):
            pygame.draw.polygon(surf, (86, 140, 178), [(ix - 20, 36), (ix + 20, 36), (ix + 8, 150), (ix - 8, 150)])
            pygame.draw.polygon(surf, (170, 225, 255), [(ix - 20, 36), (ix + 20, 36), (ix + 8, 150), (ix - 8, 150)], 2)
        for _ in range(12):
            fx, fy = rng.randint(90, w - 90), rng.randint(80, h - 80)
            pygame.draw.line(surf, (110, 170, 210), (fx, fy), (fx + rng.randint(-34, 34), fy + rng.randint(-22, 22)), 2)
        for _ in range(30):
            sx, sy = rng.randint(60, w - 60), rng.randint(50, h - 50)
            pygame.draw.circle(surf, (205, 240, 255), (sx, sy), rng.choice((1, 2)))
        pygame.draw.circle(surf, (62, 104, 138), (w // 2, h // 2), 150, 3)

    elif decor == "depths":
        # Lava pools and scorched basalt cracks
        for lx, ly, lw, lh in [(w // 2, h - 70, 260, 54), (200, 110, 120, 40), (w - 200, 110, 120, 40)]:
            pygame.draw.ellipse(surf, (178, 52, 26), (lx - lw // 2, ly - lh // 2, lw, lh))
            pygame.draw.ellipse(surf, (255, 165, 65), (lx - lw // 3, ly - lh // 3, lw * 2 // 3, lh * 2 // 3))
        for _ in range(16):
            fx, fy = rng.randint(80, w - 80), rng.randint(80, h - 80)
            pygame.draw.line(surf, (255, 120, 50), (fx, fy), (fx + rng.randint(-30, 30), fy + rng.randint(-20, 20)), 2)
        pygame.draw.rect(surf, (64, 36, 32), (w // 2 - 96, 62, 192, 86), border_radius=14)
        pygame.draw.rect(surf, (235, 130, 60), (w // 2 - 96, 62, 192, 86), 3, border_radius=14)

    # 5. Solid architectural obstacles (pillars/bookshelves/fountain)
    for obs in room_data.get("obstacles", []):
        r = scale_rect(obs)
        r.y -= PLAY_TOP
        # Drop shadow
        sh = r.move(6, 8)
        pygame.draw.rect(surf, (12, 14, 20), sh, border_radius=12)
        if room_id == "courtyard":
            # Ornate stone fountain basin
            pygame.draw.ellipse(surf, (92, 98, 106), r)
            pygame.draw.ellipse(surf, (145, 152, 162), r, 4)
            inner = r.inflate(-24, -22)
            pygame.draw.ellipse(surf, (42, 48, 56), inner)
        elif room_id == "library":
            # Heavy oak bookshelf obstacle
            pygame.draw.rect(surf, (58, 36, 30), r, border_radius=8)
            pygame.draw.rect(surf, (125, 84, 52), r, 3, border_radius=8)
            for sy in range(r.top + 18, r.bottom - 14, 28):
                pygame.draw.rect(surf, (110, 72, 44), (r.left + 8, sy + 14, r.width - 16, 4))
                for bx in range(r.left + 12, r.right - 18, 14):
                    bc = rng.choice([(185, 65, 70), (75, 140, 195), (210, 170, 70), (85, 165, 105)])
                    pygame.draw.rect(surf, bc, (bx, sy, 10, 14), border_radius=2)
        elif room_id == "forest":
            # Ancient gnarled tree trunk + canopy
            pygame.draw.rect(surf, (62, 42, 30), (r.centerx - 14, r.centery - 6, 28, r.height // 2 + 12), border_radius=6)
            pygame.draw.circle(surf, (28, 76, 48), (r.centerx, r.centery - 8), r.width // 2 + 4)
            pygame.draw.circle(surf, (46, 114, 68), (r.centerx - 6, r.centery - 14), r.width // 2 - 8)
        elif room_id == "shrine":
            # Glowing rune obelisk
            pts = [
                (r.centerx, r.top),
                (r.right - 6, r.centery),
                (r.centerx, r.bottom),
                (r.left + 6, r.centery),
            ]
            pygame.draw.polygon(surf, (64, 148, 178), pts)
            pygame.draw.polygon(surf, (165, 235, 255), pts, 3)
        elif room_id == "crypt":
            # Carved stone sarcophagus
            pygame.draw.rect(surf, (82, 80, 94), r, border_radius=12)
            pygame.draw.rect(surf, (145, 142, 162), r, 3, border_radius=12)
            pygame.draw.line(surf, (130, 126, 145), (r.centerx, r.top + 16), (r.centerx, r.bottom - 16), 4)
            pygame.draw.line(surf, (130, 126, 145), (r.left + 18, r.top + 38), (r.right - 18, r.top + 38), 4)
        else:
            # Carved stone pillar
            pygame.draw.rect(surf, _tint(base, -8), r, border_radius=10)
            pygame.draw.rect(surf, _tint(base, 26), r, 3, border_radius=10)
            inner = r.inflate(-18, -18)
            pygame.draw.rect(surf, _tint(base, 12), inner, 2, border_radius=6)

    # 6. Subtle soft inner vignette
    vig = pygame.Surface((w, h), pygame.SRCALPHA)
    for i in range(18):
        alpha = int((18 - i) * 4.5)
        pygame.draw.rect(vig, (6, 8, 14, alpha), (i * 2, i * 2, w - i * 4, h - i * 4), 2)
    surf.blit(vig, (0, 0))
    return surf


def draw_torches(screen, anim_time, room_id):
    """Draw flickering wall sconces and warm dynamic glow."""
    torch_positions = [(90, PLAY_TOP + 52), (WIDTH - 90, PLAY_TOP + 52)]
    flame_col = (115, 215, 255) if room_id in ("shrine", "sanctum") else (255, 155, 65)
    core_col = (225, 250, 255) if room_id in ("shrine", "sanctum") else (255, 235, 150)

    for idx, (tx, ty) in enumerate(torch_positions):
        flicker = math.sin(anim_time * 9.0 + idx * 2.1) * 5 + math.sin(anim_time * 17.0 + idx) * 2
        glow_r = int(58 + flicker)
        glow = pygame.Surface((glow_r * 2, glow_r * 2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*flame_col, 32), (glow_r, glow_r), glow_r)
        pygame.draw.circle(glow, (*flame_col, 52), (glow_r, glow_r), glow_r // 2)
        screen.blit(glow, (tx - glow_r, ty - glow_r))

        # Sconce bracket
        pygame.draw.rect(screen, (65, 58, 62), (tx - 6, ty + 4, 12, 20), border_radius=3)
        # Flame teardrop
        pygame.draw.circle(screen, flame_col, (tx, ty), int(9 + flicker * 0.15))
        pygame.draw.circle(screen, core_col, (tx, ty + 1), 5)


def draw_courtyard_fountain_water(screen, anim_time, purified):
    cx, cy = WIDTH // 2, PLAY_TOP + 216
    if not purified:
        return
    pulse = 0.5 + 0.5 * math.sin(anim_time * 4)
    w_surf = pygame.Surface((120, 74), pygame.SRCALPHA)
    pygame.draw.ellipse(w_surf, (65, 195, 245, 175), (8, 8, 104, 58))
    pygame.draw.ellipse(w_surf, (195, 245, 255, int(130 + 90 * pulse)), (26, 20, 68, 34), 2)
    screen.blit(w_surf, (cx - 60, cy - 37))


def draw_door_portal(screen, door, locked, anim_time, small_font):
    rect = scale_rect(door["rect"])
    pulse = 0.5 + 0.5 * math.sin(anim_time * 3.8)

    if locked:
        base_c = (155, 52, 58)
        border_c = (235, 110, 110)
    else:
        base_c = (52, 165, 108)
        border_c = (135, 245, 185)

    # Outer aura
    aura = pygame.Surface((rect.width + 20, rect.height + 20), pygame.SRCALPHA)
    pygame.draw.rect(aura, (*base_c, int(45 + 35 * pulse)), aura.get_rect(), border_radius=12)
    screen.blit(aura, (rect.x - 10, rect.y - 10))

    pygame.draw.rect(screen, base_c, rect, border_radius=8)
    pygame.draw.rect(screen, border_c, rect, 2, border_radius=8)

    # Iron bars if locked
    if locked:
        if rect.width > rect.height:
            for bx in range(rect.left + 22, rect.right - 14, 24):
                pygame.draw.line(screen, (40, 24, 28), (bx, rect.top + 3), (bx, rect.bottom - 3), 3)
        else:
            for by in range(rect.top + 20, rect.bottom - 12, 24):
                pygame.draw.line(screen, (40, 24, 28), (rect.left + 3, by), (rect.right - 3, by), 3)

    label_text = f"{'LOCKED: ' if locked else ''}{door['label']}"
    txt = small_font.render(label_text, True, (255, 255, 255))
    if txt.get_width() > rect.width - 8 and rect.width < 80:
        # Side door: draw floating pill beside the door
        pill_x = rect.right + 8 if rect.left < WIDTH // 2 else rect.left - txt.get_width() - 18
        pill = pygame.Rect(pill_x, rect.centery - 12, txt.get_width() + 14, 24)
        pygame.draw.rect(screen, (18, 24, 34), pill, border_radius=6)
        pygame.draw.rect(screen, border_c, pill, 1, border_radius=6)
        screen.blit(txt, (pill.x + 7, pill.y + 4))
    else:
        screen.blit(txt, txt.get_rect(center=rect.center))


def _draw_weapon_art(surface, weapon_id, x1, y1, x2, y2, scale=1.0, anim_time=0.0):
    w = max(2, round(4 * scale))
    if weapon_id == "hunter_bow":
        mid_x = (x1 + x2) * 0.5
        mid_y = (y1 + y2) * 0.5
        arc_r = max(8, round(15 * scale))
        bow_rect = pygame.Rect(int(mid_x - arc_r), int(mid_y - arc_r), arc_r * 2, arc_r * 2)
        pygame.draw.arc(surface, (185, 130, 72), bow_rect, -1.1, 1.1, max(2, round(3 * scale)))
        pygame.draw.line(surface, (235, 235, 225), (int(mid_x + 4 * scale), int(mid_y - arc_r + 2)), (int(mid_x + 4 * scale), int(mid_y + arc_r - 2)), max(1, round(1.5 * scale)))
    elif weapon_id == "ember_staff":
        pygame.draw.line(surface, (120, 78, 48), (int(x1), int(y1)), (int(x2), int(y2)), w)
        orb_r = max(4, round(6 * scale + math.sin(anim_time * 7) * 1.2))
        pygame.draw.circle(surface, (255, 125, 45), (int(x2), int(y2)), orb_r + 2)
        pygame.draw.circle(surface, (255, 230, 140), (int(x2), int(y2)), max(2, orb_r - 2))
    elif weapon_id == "guardian_axe":
        pygame.draw.line(surface, (130, 92, 62), (int(x1), int(y1)), (int(x2), int(y2)), w)
        head = [
            (int(x2 - 3 * scale), int(y2 - 8 * scale)),
            (int(x2 + 10 * scale), int(y2 - 12 * scale)),
            (int(x2 + 12 * scale), int(y2 + 6 * scale)),
            (int(x2 - 2 * scale), int(y2 + 3 * scale)),
        ]
        pygame.draw.polygon(surface, (195, 210, 230), head)
        pygame.draw.polygon(surface, (240, 248, 255), head, 1)
    elif weapon_id == "frost_spear":
        pygame.draw.line(surface, (110, 145, 185), (int(x1), int(y1)), (int(x2), int(y2)), w)
        tip = [(int(x2), int(y2)), (int(x2 - 9 * scale), int(y2 + 3 * scale)), (int(x2 - 3 * scale), int(y2 + 10 * scale))]
        pygame.draw.polygon(surface, (145, 235, 255), tip)
    elif weapon_id == "forge_maul":
        pygame.draw.line(surface, (115, 78, 52), (int(x1), int(y1)), (int(x2), int(y2)), w + 1)
        head = pygame.Rect(int(x2 - 9 * scale), int(y2 - 7 * scale), max(8, round(18 * scale)), max(6, round(13 * scale)))
        pygame.draw.rect(surface, (195, 135, 85), head, border_radius=3)
        pygame.draw.rect(surface, (255, 195, 110), head, 1, border_radius=3)
    elif weapon_id == "crown_blade":
        glow_r = max(6, round(10 * scale))
        g = pygame.Surface((glow_r * 2, glow_r * 2), pygame.SRCALPHA)
        pygame.draw.circle(g, (255, 215, 95, 90), (glow_r, glow_r), glow_r)
        surface.blit(g, (int(x2 - glow_r), int(y2 - glow_r)))
        pygame.draw.line(surface, (255, 225, 115), (int(x1), int(y1)), (int(x2), int(y2)), w + 1)
        pygame.draw.line(surface, (255, 250, 210), (int(x1), int(y1)), (int(x2), int(y2)), max(1, w - 2))
        # Crossguard
        pygame.draw.line(surface, (215, 165, 55), (int(x1 - 5 * scale), int(y1 - 4 * scale)), (int(x1 + 5 * scale), int(y1 + 4 * scale)), max(2, round(3 * scale)))
    elif weapon_id == "glacier_edge":
        pygame.draw.line(surface, (145, 225, 255), (int(x1), int(y1)), (int(x2), int(y2)), w + 1)
        pygame.draw.line(surface, (230, 250, 255), (int(x1), int(y1)), (int(x2), int(y2)), max(1, w - 2))
        tip = [(int(x2), int(y2 - 6 * scale)), (int(x2 + 7 * scale), int(y2 + 2 * scale)), (int(x2), int(y2 + 7 * scale)), (int(x2 - 5 * scale), int(y2 + 2 * scale))]
        pygame.draw.polygon(surface, (190, 240, 255), tip)
    elif weapon_id == "nightfang":
        pygame.draw.line(surface, (175, 115, 240), (int(x1), int(y1)), (int(x2), int(y2)), w)
        pygame.draw.line(surface, (230, 205, 255), (int(x1), int(y1)), (int(x2), int(y2)), max(1, w - 2))
        pygame.draw.polygon(surface, (245, 245, 255), [(int(x2 + 2 * scale), int(y2 - 6 * scale)), (int(x2 + 9 * scale), int(y2 + 2 * scale)), (int(x2 + 2 * scale), int(y2 + 8 * scale))])
    else:
        pygame.draw.line(surface, (200, 208, 218), (int(x1), int(y1)), (int(x2), int(y2)), w)
        pygame.draw.line(surface, (145, 115, 75), (int(x1 - 4 * scale), int(y1 - 3 * scale)), (int(x1 + 4 * scale), int(y1 + 3 * scale)), max(2, round(3 * scale)))


def draw_hero(
    surface,
    center_x,
    bottom_y,
    scale=1.0,
    facing="down",
    moving=False,
    walk_cycle=0.0,
    weapon_id="rusty_blade",
    anim_time=0.0,
    flash=0.0,
    shield=0,
    cape_color=(145, 36, 52),
    armor_color=(95, 175, 245),
):
    """Draw the animated Crownbearer hero at any scale (overworld or battle)."""
    bob = math.sin(walk_cycle) * 3 * scale if moving else math.sin(anim_time * 3.0) * 1.5 * scale
    step = math.sin(walk_cycle) * 5 * scale if moving else 0

    w = round(52 * scale)
    h = round(56 * scale)
    left = round(center_x - w / 2)
    top = round(bottom_y - h + bob)

    # Shadow
    sh_w = round(48 * scale)
    sh_h = max(8, round(16 * scale))
    sh = pygame.Surface((sh_w, sh_h), pygame.SRCALPHA)
    pygame.draw.ellipse(sh, (0, 0, 0, 115), sh.get_rect())
    surface.blit(sh, (round(center_x - sh_w / 2), round(bottom_y - sh_h / 2)))

    # Flowing cape behind body
    cape_sway = math.sin(anim_time * 4.5 + walk_cycle * 0.5) * 4 * scale
    cape_pts = [
        (left + round(10 * scale), top + round(16 * scale)),
        (left + w - round(10 * scale), top + round(16 * scale)),
        (left + w - round(4 * scale) + round(cape_sway), top + round(48 * scale)),
        (left + round(4 * scale) + round(cape_sway), top + round(48 * scale)),
    ]
    pygame.draw.polygon(surface, cape_color, cape_pts)
    pygame.draw.polygon(surface, (205, 160, 75), cape_pts, max(1, round(1.5 * scale)))

    # Legs / boots
    boot_w = max(4, round(7 * scale))
    pygame.draw.line(
        surface,
        (45, 58, 84),
        (round(center_x - 8 * scale), top + round(40 * scale)),
        (round(center_x - 8 * scale - step), round(bottom_y - 2 * scale)),
        boot_w,
    )
    pygame.draw.line(
        surface,
        (45, 58, 84),
        (round(center_x + 8 * scale), top + round(40 * scale)),
        (round(center_x + 8 * scale + step), round(bottom_y - 2 * scale)),
        boot_w,
    )

    # Armored torso
    body_rect = pygame.Rect(left + round(9 * scale), top + round(15 * scale), round(34 * scale), round(29 * scale))
    pygame.draw.rect(surface, (42, 78, 132), body_rect, border_radius=max(4, round(8 * scale)))
    # Chestplate highlight & gold crest
    chest = pygame.Rect(body_rect.left + round(5 * scale), body_rect.top + round(4 * scale), body_rect.width - round(10 * scale), round(14 * scale))
    pygame.draw.rect(surface, armor_color, chest, border_radius=max(3, round(5 * scale)))
    pygame.draw.rect(surface, (235, 195, 95), body_rect, max(1, round(2 * scale)), border_radius=max(4, round(8 * scale)))

    # Pauldrons
    for px in (body_rect.left - round(3 * scale), body_rect.right - round(7 * scale)):
        pygame.draw.circle(surface, (72, 118, 175), (px + round(5 * scale), body_rect.top + round(6 * scale)), max(3, round(6 * scale)))

    # Head & hood/hair
    head = pygame.Rect(left + round(13 * scale), top + round(1 * scale), round(26 * scale), round(23 * scale))
    pygame.draw.ellipse(surface, (232, 188, 136), head)
    # Crownbearer hair / circlet
    hair_rect = pygame.Rect(head.left - round(2 * scale), head.top - round(2 * scale), head.width + round(4 * scale), round(11 * scale))
    pygame.draw.ellipse(surface, (48, 38, 52), hair_rect)
    pygame.draw.line(
        surface,
        (245, 205, 90),
        (head.left + round(3 * scale), head.top + round(7 * scale)),
        (head.right - round(3 * scale), head.top + round(7 * scale)),
        max(1, round(2 * scale)),
    )

    # Eyes
    eye_y = head.centery + round(1 * scale)
    eye_r = max(1, round(2.2 * scale))
    if facing == "up":
        pass
    elif facing == "left":
        pygame.draw.circle(surface, (30, 40, 58), (head.centerx - round(5 * scale), eye_y), eye_r)
    elif facing == "right":
        pygame.draw.circle(surface, (30, 40, 58), (head.centerx + round(5 * scale), eye_y), eye_r)
    else:
        pygame.draw.circle(surface, (30, 40, 58), (head.centerx - round(4 * scale), eye_y), eye_r)
        pygame.draw.circle(surface, (30, 40, 58), (head.centerx + round(4 * scale), eye_y), eye_r)

    # Held weapon
    hand_x = body_rect.left - round(2 * scale) if facing == "left" else body_rect.right + round(1 * scale)
    hand_y = body_rect.centery + round(2 * scale)
    tip_dx = -20 * scale if facing == "left" else 22 * scale
    tip_dy = -18 * scale
    _draw_weapon_art(surface, weapon_id, hand_x, hand_y, hand_x + tip_dx, hand_y + tip_dy, scale=scale, anim_time=anim_time)

    # Shield barrier aura
    if shield > 0:
        sh_rad = round(34 * scale)
        sh_surf = pygame.Surface((sh_rad * 2 + 8, sh_rad * 2 + 8), pygame.SRCALPHA)
        pygame.draw.circle(sh_surf, (110, 225, 240, 42), (sh_rad + 4, sh_rad + 4), sh_rad)
        pygame.draw.circle(sh_surf, (145, 240, 255, 165), (sh_rad + 4, sh_rad + 4), sh_rad, max(2, round(2 * scale)))
        surface.blit(sh_surf, (round(center_x - sh_rad - 4), round(bottom_y - h * 0.52 - sh_rad - 4)))

    # Hit flash
    if flash > 0:
        fl = pygame.Surface((w + 16, h + 16), pygame.SRCALPHA)
        fl.fill((255, 255, 255, min(200, int(200 * flash))))
        surface.blit(fl, (left - 8, top - 8), special_flags=pygame.BLEND_RGBA_ADD)


def draw_enemy_sprite(surface, enemy, center_x, bottom_y, scale=1.0, anim_time=0.0, flash=0.0, enraged=False):
    """Draw detailed custom artwork for any of the 8 monsters/bosses."""
    kind = enemy["kind"]
    base_sz = enemy["rect"].width
    sz = round(base_sz * scale)
    bob = math.sin(anim_time * 3.4 + enemy["attack"]) * 3 * scale

    cx = round(center_x)
    cy = round(bottom_y - sz * 0.52 + bob)

    # Ground shadow
    sh_w = round(sz * 1.1)
    sh_h = max(8, round(18 * scale))
    sh = pygame.Surface((sh_w, sh_h), pygame.SRCALPHA)
    pygame.draw.ellipse(sh, (0, 0, 0, 110), sh.get_rect())
    surface.blit(sh, (cx - sh_w // 2, round(bottom_y - sh_h // 2)))

    # Enraged boss aura
    if enraged:
        aura_r = round(sz * 0.72 + math.sin(anim_time * 8) * 5 * scale)
        aura = pygame.Surface((aura_r * 2, aura_r * 2), pygame.SRCALPHA)
        ac = (255, 75, 45, 70) if kind == "wyrm" else (210, 95, 255, 75)
        pygame.draw.circle(aura, ac, (aura_r, aura_r), aura_r)
        surface.blit(aura, (cx - aura_r, cy - aura_r))

    r = pygame.Rect(cx - sz // 2, cy - sz // 2, sz, sz)
    col = enemy["color"]

    if kind == "rat":
        # Fiery tail
        tail_pts = [
            (r.right - 4, r.centery + round(6 * scale)),
            (r.right + round(16 * scale), r.centery - round(6 * scale)),
            (r.right + round(22 * scale), r.top + round(2 * scale)),
        ]
        pygame.draw.lines(surface, (235, 115, 55), False, tail_pts, max(2, round(4 * scale)))
        pygame.draw.circle(surface, (255, 195, 70), tail_pts[-1], max(3, round(4 * scale)))
        # Hunched body
        pygame.draw.ellipse(surface, col, (r.left, r.top + round(10 * scale), r.width, r.height - round(12 * scale)))
        # Ears
        pygame.draw.circle(surface, _tint(col, 25), (r.left + round(12 * scale), r.top + round(10 * scale)), max(4, round(8 * scale)))
        pygame.draw.circle(surface, _tint(col, 25), (r.right - round(12 * scale), r.top + round(10 * scale)), max(4, round(8 * scale)))
        # Glowing eyes & fangs
        pygame.draw.circle(surface, (255, 85, 55), (cx - round(8 * scale), cy - round(2 * scale)), max(2, round(3 * scale)))
        pygame.draw.circle(surface, (255, 85, 55), (cx + round(8 * scale), cy - round(2 * scale)), max(2, round(3 * scale)))

    elif kind == "slime":
        # Translucent gelatinous dome
        pygame.draw.ellipse(surface, col, r)
        # Floating book page inside
        page_rect = pygame.Rect(cx - round(10 * scale), cy - round(4 * scale), round(18 * scale), round(14 * scale))
        pygame.draw.rect(surface, (238, 226, 195), page_rect, border_radius=2)
        pygame.draw.line(surface, (120, 95, 70), (page_rect.left + 3, page_rect.top + 4), (page_rect.right - 3, page_rect.top + 4), 1)
        # Specular jelly highlight
        pygame.draw.ellipse(surface, (165, 248, 175), (r.left + round(9 * scale), r.top + round(6 * scale), r.width - round(22 * scale), r.height // 3))
        pygame.draw.ellipse(surface, (210, 255, 215), r, max(2, round(2 * scale)))
        # Eyes
        pygame.draw.circle(surface, (255, 235, 95), (cx - round(9 * scale), cy + round(2 * scale)), max(2, round(4 * scale)))
        pygame.draw.circle(surface, (255, 235, 95), (cx + round(9 * scale), cy + round(2 * scale)), max(2, round(4 * scale)))

    elif kind == "guard":
        # Halberd
        pygame.draw.line(surface, (140, 110, 75), (r.right - round(4 * scale), r.bottom), (r.right + round(4 * scale), r.top - round(16 * scale)), max(2, round(3 * scale)))
        pygame.draw.polygon(surface, (215, 225, 235), [(r.right + round(4 * scale), r.top - round(18 * scale)), (r.right + round(16 * scale), r.top - round(6 * scale)), (r.right + round(3 * scale), r.top + round(2 * scale))])
        # Armored body & kite shield
        pygame.draw.rect(surface, col, (r.left + round(6 * scale), r.top + round(12 * scale), r.width - round(12 * scale), r.height - round(12 * scale)), border_radius=round(8 * scale))
        # Plumed helm
        pygame.draw.ellipse(surface, _tint(col, 25), (cx - round(13 * scale), r.top, round(26 * scale), round(22 * scale)))
        pygame.draw.polygon(surface, (185, 55, 65), [(cx, r.top - round(12 * scale)), (cx - round(7 * scale), r.top + round(2 * scale)), (cx + round(7 * scale), r.top + round(2 * scale))])
        # Shield
        shield_r = pygame.Rect(r.left - round(4 * scale), cy - round(6 * scale), round(20 * scale), round(28 * scale))
        pygame.draw.rect(surface, (82, 102, 132), shield_r, border_radius=round(6 * scale))
        pygame.draw.rect(surface, (225, 190, 95), shield_r, max(1, round(2 * scale)), border_radius=round(6 * scale))
        # Visor glow
        pygame.draw.line(surface, (255, 110, 80), (cx - round(6 * scale), r.top + round(11 * scale)), (cx + round(6 * scale), r.top + round(11 * scale)), max(2, round(2 * scale)))

    elif kind == "wolf":
        # Fur tuft body
        pygame.draw.ellipse(surface, col, (r.left + round(2 * scale), r.top + round(12 * scale), r.width - round(4 * scale), r.height - round(14 * scale)))
        # Pointed ears
        pygame.draw.polygon(surface, _tint(col, -15), [(r.left + round(8 * scale), r.top + round(14 * scale)), (r.left + round(14 * scale), r.top - round(6 * scale)), (r.left + round(24 * scale), r.top + round(12 * scale))])
        pygame.draw.polygon(surface, _tint(col, -15), [(r.right - round(8 * scale), r.top + round(14 * scale)), (r.right - round(14 * scale), r.top - round(6 * scale)), (r.right - round(24 * scale), r.top + round(12 * scale))])
        # Snout & fangs
        pygame.draw.ellipse(surface, _tint(col, 22), (cx - round(10 * scale), cy + round(4 * scale), round(20 * scale), round(14 * scale)))
        pygame.draw.polygon(surface, (245, 245, 245), [(cx - round(6 * scale), cy + round(12 * scale)), (cx - round(4 * scale), cy + round(19 * scale)), (cx - round(2 * scale), cy + round(12 * scale))])
        pygame.draw.polygon(surface, (245, 245, 245), [(cx + round(2 * scale), cy + round(12 * scale)), (cx + round(4 * scale), cy + round(19 * scale)), (cx + round(6 * scale), cy + round(12 * scale))])
        # Glowing eyes
        pygame.draw.circle(surface, (145, 255, 95), (cx - round(9 * scale), cy - round(2 * scale)), max(2, round(3.5 * scale)))
        pygame.draw.circle(surface, (145, 255, 95), (cx + round(9 * scale), cy - round(2 * scale)), max(2, round(3.5 * scale)))

    elif kind == "shade":
        # Floating spectral robe
        pts = [
            (cx, r.top),
            (r.right, cy + round(8 * scale)),
            (r.right - round(8 * scale), r.bottom + round(10 * scale)),
            (cx, r.bottom + round(18 * scale)),
            (r.left + round(8 * scale), r.bottom + round(10 * scale)),
            (r.left, cy + round(8 * scale)),
        ]
        pygame.draw.polygon(surface, (78, 52, 132), pts)
        pygame.draw.polygon(surface, (165, 130, 235), pts, max(1, round(2 * scale)))
        # Hood shadow & soul eyes
        pygame.draw.circle(surface, (30, 18, 55), (cx, r.top + round(18 * scale)), round(14 * scale))
        pygame.draw.circle(surface, (115, 235, 255), (cx - round(5 * scale), r.top + round(18 * scale)), max(2, round(3 * scale)))
        pygame.draw.circle(surface, (115, 235, 255), (cx + round(5 * scale), r.top + round(18 * scale)), max(2, round(3 * scale)))
        # Orbiting rune
        rx = cx + math.cos(anim_time * 3.5) * round(28 * scale)
        ry = cy + math.sin(anim_time * 3.5) * round(10 * scale)
        pygame.draw.circle(surface, (95, 225, 245), (round(rx), round(ry)), max(2, round(4 * scale)))

    elif kind == "skeleton":
        # Dark cape + greatsword
        pygame.draw.line(surface, (205, 215, 230), (r.left - round(8 * scale), r.bottom), (r.left + round(6 * scale), r.top - round(12 * scale)), max(3, round(4 * scale)))
        pygame.draw.rect(surface, (62, 58, 72), (r.left + round(6 * scale), r.top + round(16 * scale), r.width - round(12 * scale), r.height - round(16 * scale)), border_radius=round(8 * scale))
        # Ribcage lines
        for ry in range(cy, r.bottom - round(8 * scale), max(4, round(6 * scale))):
            pygame.draw.line(surface, col, (cx - round(10 * scale), ry), (cx + round(10 * scale), ry), max(2, round(2.5 * scale)))
        # Horned skull
        pygame.draw.circle(surface, col, (cx, r.top + round(14 * scale)), round(15 * scale))
        pygame.draw.polygon(surface, (165, 162, 145), [(cx - round(12 * scale), r.top + round(8 * scale)), (cx - round(24 * scale), r.top - round(10 * scale)), (cx - round(6 * scale), r.top + round(2 * scale))])
        pygame.draw.polygon(surface, (165, 162, 145), [(cx + round(12 * scale), r.top + round(8 * scale)), (cx + round(24 * scale), r.top - round(10 * scale)), (cx + round(6 * scale), r.top + round(2 * scale))])
        pygame.draw.circle(surface, (95, 225, 255), (cx - round(5 * scale), r.top + round(14 * scale)), max(2, round(3 * scale)))
        pygame.draw.circle(surface, (95, 225, 255), (cx + round(5 * scale), r.top + round(14 * scale)), max(2, round(3 * scale)))

    elif kind == "wyrm":
        wing_flap = math.sin(anim_time * 5.0) * 8 * scale
        # Dragon wings
        left_wing = [(cx - round(14 * scale), cy), (r.left - round(32 * scale), r.top - round(14 * scale) + wing_flap), (r.left - round(18 * scale), r.bottom - round(12 * scale))]
        right_wing = [(cx + round(14 * scale), cy), (r.right + round(32 * scale), r.top - round(14 * scale) + wing_flap), (r.right + round(18 * scale), r.bottom - round(12 * scale))]
        pygame.draw.polygon(surface, (145, 42, 32), left_wing)
        pygame.draw.polygon(surface, (235, 120, 60), left_wing, max(1, round(2 * scale)))
        pygame.draw.polygon(surface, (145, 42, 32), right_wing)
        pygame.draw.polygon(surface, (235, 120, 60), right_wing, max(1, round(2 * scale)))
        # Dragon body & magma chest
        pygame.draw.ellipse(surface, col, r)
        pygame.draw.ellipse(surface, (255, 165, 65), (cx - round(18 * scale), cy, round(36 * scale), round(28 * scale)))
        # Horns & fierce eyes
        pygame.draw.polygon(surface, (245, 195, 95), [(cx - round(18 * scale), r.top + round(10 * scale)), (cx - round(32 * scale), r.top - round(22 * scale)), (cx - round(6 * scale), r.top + round(6 * scale))])
        pygame.draw.polygon(surface, (245, 195, 95), [(cx + round(18 * scale), r.top + round(10 * scale)), (cx + round(32 * scale), r.top - round(22 * scale)), (cx + round(6 * scale), r.top + round(6 * scale))])
        pygame.draw.circle(surface, (255, 240, 120), (cx - round(12 * scale), cy - round(10 * scale)), max(3, round(4.5 * scale)))
        pygame.draw.circle(surface, (255, 240, 120), (cx + round(12 * scale), cy - round(10 * scale)), max(3, round(4.5 * scale)))

    elif kind == "mimic":
        jaw_open = round((4 + math.sin(anim_time * 6) * 3) * scale)
        # Chest lower box
        lower = pygame.Rect(r.left, cy - round(2 * scale) + jaw_open, r.width, r.height // 2)
        pygame.draw.rect(surface, (135, 84, 42), lower, border_radius=round(6 * scale))
        pygame.draw.rect(surface, (235, 190, 70), lower, max(2, round(2.5 * scale)), border_radius=round(6 * scale))
        # Dark maw & glowing eye + tongue
        maw = pygame.Rect(r.left + round(4 * scale), cy - round(10 * scale), r.width - round(8 * scale), round(16 * scale) + jaw_open)
        pygame.draw.rect(surface, (42, 14, 24), maw)
        pygame.draw.ellipse(surface, (215, 65, 95), (cx - round(10 * scale), cy + round(2 * scale), round(20 * scale), round(10 * scale)))
        pygame.draw.circle(surface, (255, 225, 85), (cx, cy - round(3 * scale)), max(3, round(5 * scale)))
        # Fangs
        for fx in range(r.left + round(8 * scale), r.right - round(6 * scale), max(5, round(9 * scale))):
            pygame.draw.polygon(surface, (245, 245, 240), [(fx, cy - round(8 * scale)), (fx + round(3 * scale), cy), (fx + round(6 * scale), cy - round(8 * scale))])
        # Chest lid
        lid = pygame.Rect(r.left, r.top - jaw_open, r.width, r.height // 2 - round(4 * scale))
        pygame.draw.rect(surface, (165, 105, 52), lid, border_radius=round(8 * scale))
        pygame.draw.rect(surface, (255, 210, 85), lid, max(2, round(2.5 * scale)), border_radius=round(8 * scale))

    elif kind == "golem":
        # Orbiting astral ring
        pygame.draw.ellipse(surface, (115, 195, 255), r.inflate(round(16 * scale), -round(18 * scale)), max(2, round(2.5 * scale)))
        # Floating stone torso
        pts = [(cx, r.top), (r.right - round(4 * scale), cy), (cx, r.bottom), (r.left + round(4 * scale), cy)]
        pygame.draw.polygon(surface, (74, 96, 148), pts)
        pygame.draw.polygon(surface, (175, 220, 255), pts, max(2, round(2 * scale)))
        pygame.draw.circle(surface, (155, 235, 255), (cx, cy), round(11 * scale))
        pygame.draw.circle(surface, (255, 255, 255), (cx, cy), round(5 * scale))

    elif kind == "gargoyle":
        wing_f = math.sin(anim_time * 6) * 6 * scale
        pygame.draw.polygon(surface, (115, 48, 42), [(cx - round(10 * scale), cy), (r.left - round(22 * scale), r.top - round(8 * scale) + wing_f), (r.left - round(10 * scale), r.bottom - round(8 * scale))])
        pygame.draw.polygon(surface, (115, 48, 42), [(cx + round(10 * scale), cy), (r.right + round(22 * scale), r.top - round(8 * scale) + wing_f), (r.right + round(10 * scale), r.bottom - round(8 * scale))])
        pygame.draw.rect(surface, col, r.inflate(-round(6 * scale), -round(4 * scale)), border_radius=round(10 * scale))
        pygame.draw.polygon(surface, (235, 145, 75), [(cx - round(10 * scale), r.top + round(6 * scale)), (cx - round(18 * scale), r.top - round(10 * scale)), (cx - round(3 * scale), r.top + round(6 * scale))])
        pygame.draw.polygon(surface, (235, 145, 75), [(cx + round(10 * scale), r.top + round(6 * scale)), (cx + round(18 * scale), r.top - round(10 * scale)), (cx + round(3 * scale), r.top + round(6 * scale))])
        pygame.draw.circle(surface, (255, 205, 85), (cx - round(8 * scale), cy - round(6 * scale)), max(2, round(3.5 * scale)))
        pygame.draw.circle(surface, (255, 205, 85), (cx + round(8 * scale), cy - round(6 * scale)), max(2, round(3.5 * scale)))

    elif kind == "treant":
        pygame.draw.rect(surface, (78, 56, 42), (cx - round(14 * scale), cy - round(6 * scale), round(28 * scale), round(34 * scale)), border_radius=round(6 * scale))
        pygame.draw.circle(surface, (52, 118, 66), (cx, r.top + round(20 * scale)), round(24 * scale))
        pygame.draw.circle(surface, (145, 245, 125), (cx - round(10 * scale), r.top + round(14 * scale)), max(3, round(5 * scale)))
        pygame.draw.circle(surface, (145, 245, 125), (cx + round(12 * scale), r.top + round(22 * scale)), max(3, round(4 * scale)))
        pygame.draw.circle(surface, (255, 185, 85), (cx - round(7 * scale), cy - round(2 * scale)), max(2, round(3 * scale)))
        pygame.draw.circle(surface, (255, 185, 85), (cx + round(7 * scale), cy - round(2 * scale)), max(2, round(3 * scale)))

    elif kind == "weaver":
        flap = math.sin(anim_time * 7) * 7 * scale
        pygame.draw.ellipse(surface, (125, 165, 235), (r.left - round(16 * scale), r.top + round(4 * scale) + flap, round(28 * scale), round(34 * scale)))
        pygame.draw.ellipse(surface, (125, 165, 235), (r.right - round(12 * scale), r.top + round(4 * scale) + flap, round(28 * scale), round(34 * scale)))
        pygame.draw.ellipse(surface, (195, 220, 255), r.inflate(-round(18 * scale), -round(4 * scale)))
        pygame.draw.circle(surface, (255, 245, 165), (cx - round(5 * scale), cy - round(8 * scale)), max(2, round(3 * scale)))
        pygame.draw.circle(surface, (255, 245, 165), (cx + round(5 * scale), cy - round(8 * scale)), max(2, round(3 * scale)))

    elif kind == "keeper":
        # Twin starlight blades behind
        pygame.draw.line(surface, (140, 225, 255), (r.left - round(16 * scale), r.bottom), (r.left + round(10 * scale), r.top - round(16 * scale)), max(3, round(4 * scale)))
        pygame.draw.line(surface, (140, 225, 255), (r.right + round(16 * scale), r.bottom), (r.right - round(10 * scale), r.top - round(16 * scale)), max(3, round(4 * scale)))
        # Astral cloak & armored core
        cloak = [(cx, r.top + round(6 * scale)), (r.right, r.bottom), (r.left, r.bottom)]
        pygame.draw.polygon(surface, (78, 46, 122), cloak)
        pygame.draw.polygon(surface, (215, 175, 255), cloak, max(1, round(2 * scale)))
        pygame.draw.circle(surface, col, (cx, cy), round(sz * 0.34))
        pygame.draw.circle(surface, (255, 220, 120), (cx, cy), round(sz * 0.14))
        # Floating Shattered Crown halo
        crown_y = r.top - round(6 * scale) + math.sin(anim_time * 4) * 3 * scale
        for dx, dh in [(-18, 12), (0, 18), (18, 12)]:
            px = cx + round(dx * scale)
            pygame.draw.polygon(surface, (255, 215, 95), [(px - round(6 * scale), crown_y), (px, crown_y - round(dh * scale)), (px + round(6 * scale), crown_y)])
        # Glowing monarch eyes
        pygame.draw.circle(surface, (255, 235, 145), (cx - round(9 * scale), cy - round(12 * scale)), max(2, round(4 * scale)))
        pygame.draw.circle(surface, (255, 235, 145), (cx + round(9 * scale), cy - round(12 * scale)), max(2, round(4 * scale)))

    elif kind == "bandit":
        # Hooded cutthroat with iron bar
        pygame.draw.line(surface, (120, 125, 135), (r.right - round(6 * scale), r.bottom), (r.right + round(14 * scale), r.top - round(10 * scale)), max(3, round(5 * scale)))
        pygame.draw.rect(surface, col, (r.left + round(8 * scale), r.top + round(14 * scale), r.width - round(16 * scale), r.height - round(14 * scale)), border_radius=round(8 * scale))
        pygame.draw.polygon(surface, (92, 58, 40), [(cx, r.top - round(4 * scale)), (r.left + round(10 * scale), r.top + round(20 * scale)), (r.right - round(10 * scale), r.top + round(20 * scale))])
        pygame.draw.circle(surface, (226, 184, 140), (cx, r.top + round(17 * scale)), round(10 * scale))
        pygame.draw.rect(surface, (60, 40, 32), (cx - round(10 * scale), r.top + round(14 * scale), round(20 * scale), round(7 * scale)))
        pygame.draw.circle(surface, (255, 200, 90), (cx - round(4 * scale), r.top + round(18 * scale)), max(1, round(2 * scale)))
        pygame.draw.circle(surface, (255, 200, 90), (cx + round(4 * scale), r.top + round(18 * scale)), max(1, round(2 * scale)))
        pygame.draw.rect(surface, (70, 48, 34), (r.left + round(4 * scale), cy, r.width - round(8 * scale), round(8 * scale)), border_radius=3)
        pygame.draw.rect(surface, (235, 195, 95), (cx - round(5 * scale), cy, round(10 * scale), round(8 * scale)), border_radius=2)

    elif kind == "wight":
        # Hooded wraith with cold flame
        pts = [(cx, r.top - round(4 * scale)), (r.right, cy + round(10 * scale)), (r.right - round(10 * scale), r.bottom + round(8 * scale)), (r.left + round(10 * scale), r.bottom + round(8 * scale)), (r.left, cy + round(10 * scale))]
        pygame.draw.polygon(surface, col, pts)
        pygame.draw.polygon(surface, (180, 220, 220), pts, max(2, round(2 * scale)))
        pygame.draw.circle(surface, (28, 40, 46), (cx, r.top + round(20 * scale)), round(13 * scale))
        pygame.draw.circle(surface, (130, 255, 235), (cx - round(5 * scale), r.top + round(20 * scale)), max(2, round(3.5 * scale)))
        pygame.draw.circle(surface, (130, 255, 235), (cx + round(5 * scale), r.top + round(20 * scale)), max(2, round(3.5 * scale)))
        fy = r.top - round(16 * scale) + math.sin(anim_time * 6) * 3 * scale
        pygame.draw.circle(surface, (120, 235, 255), (r.right - round(6 * scale), round(fy)), max(3, round(6 * scale)))
        pygame.draw.circle(surface, (225, 255, 255), (r.right - round(6 * scale), round(fy)), max(1, round(3 * scale)))

    elif kind == "revenant":
        # Frozen knight with ice blade and shards
        pygame.draw.line(surface, (175, 235, 255), (r.left - round(8 * scale), r.bottom), (r.left + round(2 * scale), r.top - round(16 * scale)), max(3, round(5 * scale)))
        pygame.draw.rect(surface, col, (r.left + round(8 * scale), r.top + round(12 * scale), r.width - round(16 * scale), r.height - round(12 * scale)), border_radius=round(9 * scale))
        pygame.draw.ellipse(surface, (200, 235, 255), (cx - round(13 * scale), r.top, round(26 * scale), round(23 * scale)))
        pygame.draw.rect(surface, (40, 62, 86), (cx - round(9 * scale), r.top + round(10 * scale), round(18 * scale), round(5 * scale)))
        for sx in (-1, 1):
            bx = cx + sx * round(24 * scale)
            by = r.top - round(4 * scale) + math.sin(anim_time * 5 + sx) * 4 * scale
            shard = [(round(bx), round(by - 10 * scale)), (round(bx + 5 * scale), round(by)), (round(bx), round(by + 10 * scale)), (round(bx - 5 * scale), round(by))]
            pygame.draw.polygon(surface, (170, 230, 255), shard)
        pygame.draw.circle(surface, (130, 240, 255), (cx - round(5 * scale), r.top + round(12 * scale)), max(2, round(3 * scale)))
        pygame.draw.circle(surface, (130, 240, 255), (cx + round(5 * scale), r.top + round(12 * scale)), max(2, round(3 * scale)))

    elif kind == "serpent":
        # Coiled magma serpent with burning crest
        coil = [
            (r.left, r.bottom - round(4 * scale)),
            (r.left + round(12 * scale), r.bottom - round(24 * scale)),
            (cx, r.bottom - round(10 * scale)),
            (r.right - round(12 * scale), r.bottom - round(28 * scale)),
            (r.right, r.bottom - round(6 * scale)),
        ]
        pygame.draw.lines(surface, (190, 62, 34), False, coil, max(8, round(16 * scale)))
        pygame.draw.lines(surface, (255, 150, 65), False, coil, max(3, round(5 * scale)))
        neck_pts = [(cx + round(10 * scale), r.bottom - round(20 * scale)), (cx + round(4 * scale), cy - round(4 * scale)), (cx, r.top + round(14 * scale))]
        pygame.draw.lines(surface, col, False, neck_pts, max(10, round(24 * scale)))
        pygame.draw.ellipse(surface, col, (cx - round(22 * scale), r.top, round(48 * scale), round(34 * scale)))
        pygame.draw.polygon(surface, (255, 205, 95), [(cx - round(16 * scale), r.top + round(4 * scale)), (cx - round(30 * scale), r.top - round(26 * scale)), (cx - round(4 * scale), r.top)])
        pygame.draw.polygon(surface, (255, 205, 95), [(cx + round(16 * scale), r.top + round(4 * scale)), (cx + round(30 * scale), r.top - round(26 * scale)), (cx + round(4 * scale), r.top)])
        pygame.draw.circle(surface, (255, 245, 130), (cx - round(10 * scale), r.top + round(16 * scale)), max(3, round(4.5 * scale)))
        pygame.draw.circle(surface, (255, 245, 130), (cx + round(10 * scale), r.top + round(16 * scale)), max(3, round(4.5 * scale)))
        flame = math.sin(anim_time * 9) * 4 * scale
        pygame.draw.polygon(surface, (255, 190, 70), [(cx, r.top - round(26 * scale) + round(flame)), (cx - round(7 * scale), r.top - round(8 * scale)), (cx + round(7 * scale), r.top - round(8 * scale))])

    if flash > 0:
        fl = pygame.Surface((sz + 24, sz + 24), pygame.SRCALPHA)
        pygame.draw.ellipse(fl, (255, 255, 255, min(210, int(210 * flash))), fl.get_rect())
        surface.blit(fl, (cx - sz // 2 - 12, cy - sz // 2 - 12), special_flags=pygame.BLEND_RGBA_ADD)


def draw_item_sprite(surface, item, anim_time, small_font, locked=False):
    rect = scale_rect(item["rect"])
    bob = round(math.sin(anim_time * 4 + rect.x * 0.02) * 4)
    rect.y += bob

    # Soft radial aura
    glow_r = rect.width // 2 + 16
    glow = pygame.Surface((glow_r * 2, glow_r * 2), pygame.SRCALPHA)
    pygame.draw.circle(glow, (*item["color"], 55 if not locked else 22), (glow_r, glow_r), glow_r)
    surface.blit(glow, (rect.centerx - glow_r, rect.centery - glow_r))

    kind = item["kind"]
    cx, cy = rect.center

    if kind == "key":
        pygame.draw.circle(surface, item["color"], (cx - 6, cy - 4), 8, 3)
        pygame.draw.line(surface, item["color"], (cx, cy - 2), (cx + 12, cy + 8), 4)
        pygame.draw.line(surface, item["color"], (cx + 7, cy + 4), (cx + 4, cy + 9), 3)
        pygame.draw.line(surface, item["color"], (cx + 11, cy + 7), (cx + 8, cy + 12), 3)
    elif kind == "potion":
        pygame.draw.rect(surface, (165, 125, 85), (cx - 4, rect.top + 2, 8, 6), border_radius=2)
        pygame.draw.circle(surface, (215, 48, 68), (cx, cy + 3), 12)
        pygame.draw.circle(surface, (255, 150, 165), (cx - 4, cy), 4)
        pygame.draw.circle(surface, (245, 235, 240), (cx, cy + 3), 12, 2)
    elif kind == "weapon":
        pygame.draw.rect(surface, (30, 36, 48), rect, border_radius=10)
        pygame.draw.rect(surface, item["color"], rect, 2, border_radius=10)
        _draw_weapon_art(surface, item["weapon"], rect.left + 8, rect.bottom - 8, rect.right - 8, rect.top + 8, scale=0.85, anim_time=anim_time)
    elif kind == "relic":
        pts = [(cx, rect.top), (rect.right, cy), (cx, rect.bottom), (rect.left, cy)]
        pygame.draw.polygon(surface, item["color"], pts)
        pygame.draw.polygon(surface, (235, 255, 255), pts, 2)
        pygame.draw.circle(surface, (255, 255, 255), (cx, cy), 5)
    elif kind == "crown":
        pts = [
            (rect.left + 2, cy + 8),
            (rect.left + 8, rect.top + 4),
            (cx - 8, cy),
            (cx, rect.top),
            (cx + 8, cy),
            (rect.right - 8, rect.top + 4),
            (rect.right - 2, cy + 8),
        ]
        pygame.draw.polygon(surface, (255, 215, 85), pts)
        pygame.draw.rect(surface, (220, 155, 45), (rect.left + 2, cy + 8, rect.width - 4, 10), border_radius=3)
        pygame.draw.circle(surface, (95, 215, 255), (cx, cy + 2), 4)
    elif kind in ("heart_crystal", "focus_crystal"):
        pts = [(cx, rect.top + 1), (rect.right - 3, cy - 2), (cx, rect.bottom - 1), (rect.left + 3, cy - 2)]
        pygame.draw.polygon(surface, item["color"], pts)
        pygame.draw.polygon(surface, (255, 255, 255), pts, 2)
    elif kind == "whetstone":
        pygame.draw.polygon(surface, (155, 162, 175), [(rect.left + 2, cy + 8), (rect.left + 12, rect.top + 6), (rect.right - 2, rect.top + 10), (rect.right - 10, rect.bottom - 4)])
        pygame.draw.circle(surface, (255, 220, 120), (cx + 4, cy - 6), 3)
    elif kind == "lore":
        pygame.draw.rect(surface, (78, 86, 104), rect.inflate(-6, -4), border_radius=5)
        pygame.draw.rect(surface, item["color"], rect.inflate(-6, -4), 2, border_radius=5)
        pygame.draw.line(surface, (235, 240, 255), (rect.left + 9, cy - 4), (rect.right - 9, cy - 4), 2)
        pygame.draw.line(surface, (235, 240, 255), (rect.left + 9, cy + 3), (rect.right - 9, cy + 3), 2)
    elif kind == "fountain":
        pygame.draw.circle(surface, (115, 225, 255) if not locked else (95, 105, 115), (cx, cy), 14)
        pygame.draw.circle(surface, (230, 250, 255), (cx, cy), 14, 2)
    elif kind == "chest":
        pygame.draw.rect(surface, (145, 92, 42), rect, border_radius=6)
        pygame.draw.rect(surface, (245, 200, 75), rect, 3, border_radius=6)
        pygame.draw.line(surface, (245, 200, 75), (rect.left + 2, cy), (rect.right - 2, cy), 3)
        pygame.draw.rect(surface, (255, 230, 125), (cx - 4, cy - 3, 8, 8), border_radius=2)
    elif kind == "crate":
        pygame.draw.rect(surface, item["color"], rect, border_radius=5)
        pygame.draw.rect(surface, (90, 62, 38), rect, 2, border_radius=5)
        pygame.draw.line(surface, (90, 62, 38), rect.topleft, rect.bottomright, 2)
        pygame.draw.line(surface, (90, 62, 38), rect.topright, rect.bottomleft, 2)
    elif kind == "accessory":
        pygame.draw.circle(surface, item["color"], (cx, cy), 12, 4)
        pygame.draw.polygon(surface, (255, 255, 255), [(cx, cy - 15), (cx + 6, cy - 9), (cx, cy - 3), (cx - 6, cy - 9)])
    elif kind == "npc":
        npc_id = item.get("npc_id", "")
        npc_robes = {
            "lyra": (118, 82, 175),
            "brokk": (175, 88, 54),
            "elara": (95, 175, 168),
            "mira": (185, 105, 65),
            "orin": (105, 125, 195),
        }
        robe_c = npc_robes.get(npc_id, (95, 175, 168))
        pygame.draw.rect(surface, robe_c, (rect.left + 6, rect.top + 14, rect.width - 12, rect.height - 14), border_radius=8)
        pygame.draw.circle(surface, (232, 190, 142), (cx, rect.top + 12), 11)
        pygame.draw.arc(surface, tuple(max(20, c - 30) for c in robe_c), (cx - 13, rect.top - 1, 26, 20), 0, math.pi, 5)
        if npc_id == "brokk":
            pygame.draw.line(surface, (215, 195, 175), (rect.right + 4, rect.bottom), (rect.right + 4, rect.top + 8), 4)
            pygame.draw.rect(surface, (190, 200, 215), (rect.right - 2, rect.top + 4, 12, 8))
    elif kind == "merchant":
        # Friendly traveling merchant with cloak, hood, pack, and warm lantern
        pygame.draw.ellipse(surface, (60, 48, 36), (rect.left - 4, rect.top + 8, 16, 26))
        pygame.draw.rect(surface, (78, 118, 92), (rect.left + 6, rect.top + 14, rect.width - 12, rect.height - 14), border_radius=8)
        pygame.draw.circle(surface, (230, 188, 140), (cx, rect.top + 12), 11)
        pygame.draw.arc(surface, (52, 85, 65), (cx - 13, rect.top - 1, 26, 20), 0, math.pi, 5)
        # Warm lantern
        lx, ly = rect.right + 4, cy + 4
        pygame.draw.circle(surface, (255, 215, 95), (lx, ly), 6)
        pygame.draw.circle(surface, (255, 245, 185), (lx, ly), 3)
    else:
        pygame.draw.rect(surface, item["color"], rect, border_radius=8)

    # Crisp label pill under item
    label = item["name"] if not locked else f"{item['name']} (Guarded)"
    txt = small_font.render(label, True, (245, 248, 255) if not locked else (180, 165, 165))
    tx = cx - txt.get_width() // 2
    ty = rect.bottom + 4
    bg = pygame.Rect(tx - 6, ty - 2, txt.get_width() + 12, txt.get_height() + 4)
    pill = pygame.Surface((bg.width, bg.height), pygame.SRCALPHA)
    pygame.draw.rect(pill, (12, 16, 24, 175), pill.get_rect(), border_radius=5)
    surface.blit(pill, bg.topleft)
    surface.blit(txt, (tx, ty))


def draw_skill_icon(surface, skill_id, cx, cy, radius):
    """Draw a crisp vector emblem inside an ability tree node or skill card."""
    c = (255, 255, 255)
    if skill_id == "power_strike":
        pygame.draw.line(surface, c, (cx - radius * 0.45, cy + radius * 0.45), (cx + radius * 0.45, cy - radius * 0.45), 4)
        pygame.draw.line(surface, (255, 220, 140), (cx - radius * 0.35, cy + radius * 0.15), (cx - radius * 0.1, cy + radius * 0.4), 3)
    elif skill_id == "healing_light":
        pygame.draw.rect(surface, c, (cx - 4, cy - radius * 0.45, 8, radius * 0.9), border_radius=2)
        pygame.draw.rect(surface, c, (cx - radius * 0.45, cy - 4, radius * 0.9, 8), border_radius=2)
    elif skill_id == "whirlwind":
        rect = pygame.Rect(cx - radius * 0.45, cy - radius * 0.45, radius * 0.9, radius * 0.9)
        pygame.draw.arc(surface, c, rect, 0.4, 2.7, 3)
        pygame.draw.arc(surface, c, rect, 3.5, 5.8, 3)
    elif skill_id == "ember_bolt":
        pts = [(cx, cy - radius * 0.52), (cx + radius * 0.38, cy + radius * 0.15), (cx, cy + radius * 0.5), (cx - radius * 0.38, cy + radius * 0.15)]
        pygame.draw.polygon(surface, (255, 235, 150), pts)
    elif skill_id == "guardian_oath":
        pts = [(cx - radius * 0.38, cy - radius * 0.4), (cx + radius * 0.38, cy - radius * 0.4), (cx + radius * 0.32, cy + radius * 0.12), (cx, cy + radius * 0.48), (cx - radius * 0.32, cy + radius * 0.12)]
        pygame.draw.polygon(surface, c, pts, 3)
    elif skill_id == "shadow_step":
        pts = [(cx - radius * 0.4, cy + radius * 0.4), (cx + radius * 0.42, cy - radius * 0.42), (cx + radius * 0.05, cy - radius * 0.05), (cx + radius * 0.35, cy + radius * 0.25)]
        pygame.draw.lines(surface, c, False, pts, 3)
    elif skill_id == "solar_flash":
        pygame.draw.circle(surface, (255, 240, 170), (cx, cy), radius * 0.28)
        for k in range(8):
            a = k * math.pi / 4
            pygame.draw.line(
                surface, c,
                (cx + math.cos(a) * radius * 0.4, cy + math.sin(a) * radius * 0.4),
                (cx + math.cos(a) * radius * 0.58, cy + math.sin(a) * radius * 0.58),
                3,
            )
    elif skill_id == "frost_nova":
        for k in range(6):
            a = k * math.pi / 3
            px = cx + math.cos(a) * radius * 0.42
            py = cy + math.sin(a) * radius * 0.42
            pygame.draw.line(surface, c, (cx, cy), (px, py), 3)
        pygame.draw.circle(surface, (190, 240, 255), (cx, cy), radius * 0.2)
