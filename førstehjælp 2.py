import pygame
import sys
import math

pygame.init()

# --- Konstanter ---
W, H = 900, 650
FPS = 60
WHITE   = (255, 255, 255)
BLACK   = (10, 10, 10)
RED     = (220, 50, 50)
DARKRED = (160, 30, 30)
LIGHT   = (245, 240, 235)
CARD_BG = (255, 253, 250)
GREY    = (120, 120, 120)
LGREY   = (200, 195, 190)
GREEN   = (50, 180, 100)
ORANGE  = (230, 140, 40)
BLUE    = (50, 130, 210)

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Førstehjælp – Guide")
clock = pygame.time.Clock()

# --- Fonte ---
try:
    font_title  = pygame.font.SysFont("Georgia", 36, bold=True)
    font_head   = pygame.font.SysFont("Georgia", 22, bold=True)
    font_body   = pygame.font.SysFont("Georgia", 16)
    font_small  = pygame.font.SysFont("Georgia", 13)
    font_btn    = pygame.font.SysFont("Georgia", 17, bold=True)
    font_num    = pygame.font.SysFont("Georgia", 28, bold=True)
    font_tag    = pygame.font.SysFont("Georgia", 12, bold=True)
except:
    font_title  = pygame.font.SysFont(None, 36)
    font_head   = pygame.font.SysFont(None, 22)
    font_body   = pygame.font.SysFont(None, 16)
    font_small  = pygame.font.SysFont(None, 13)
    font_btn    = pygame.font.SysFont(None, 17)
    font_num    = pygame.font.SysFont(None, 28)
    font_tag    = pygame.font.SysFont(None, 12)

# --- Data ---
situations = [
    {
        "title": "Hjertestop",
        "icon": "+",
        "color": RED,
        "tag": "KRITISK",
        "tag_color": RED,
        "steps": [
            "Tjek om personen reagerer – råb og ryst forsigtigt.",
            "Ring 1-1-2 eller bed en anden om at ringe.",
            "Læg personen på ryggen på en hård, flad overflade.",
            "Placer hælene af dine hænder midt på brystkassen.",
            "Giv 30 brystkomprimeringer – 5–6 cm dybt, 100–120/min.",
            "Giv 2 indblæsninger: løft hagen, klem næsen og blæs langsomt ind i 1 sek.",
            "Fortsæt 30:2 til ambulancen ankommer eller AED er klar.",
            "Brug AED så hurtigt som muligt – følg dens anvisninger.",
        ],
        "tip": "Synger du 'Stayin' Alive' af Bee Gees, rammer du ca. det rigtige tempo (103 BPM).",
        "call": True,
    },
    {
        "title": "Bevidstløs voksen",
        "icon": "~",
        "color": (100, 80, 180),
        "tag": "KRITISK",
        "tag_color": RED,
        "steps": [
            "Tjek om personen reagerer – råb og ryst.",
            "Ring 1-1-2 straks.",
            "Tjek om personen trækker vejret normalt (se, hør, mærk).",
            "Hvis vejrtrækning: læg personen i stabilt sideleje.",
            "Bøj knæet øverst og placer hånden under kinden.",
            "Hold luftvejen fri – hagen let bagover.",
            "Overvåg vejrtrækning kontinuerligt til hjælp ankommer.",
            "Hvis vejrtrækning stopper: start HLR (se 'Hjertestop').",
        ],
        "tip": "Stabilt sideleje forhindrer personen i at kvæles på opkast.",
        "call": True,
    },
    {
        "title": "Kvælning",
        "icon": "!",
        "color": ORANGE,
        "tag": "AKUT",
        "tag_color": ORANGE,
        "steps": [
            "Spørg: 'Kvæler du?' – kan personen hoste eller tale?",
            "Opfordr til kraftig hostning – det er mest effektivt.",
            "Bøj personen fremover og giv 5 hårde slag mellem skulderbladene med håndroden.",
            "Skiftevis 5 rygsslag og 5 mavegreb (Heimlich-manøvren).",
            "Heimlich: stå bag personen, knytnæve mellem navle og brystkassen, ryk hårdt ind og opad.",
            "Ring 1-1-2 hvis genstanden ikke kommer ud efter 5 runder.",
            "Hvis personen mister bevidstheden: læg ned og start HLR.",
        ],
        "tip": "Hos gravide og svært overvægtige: brug brystkomprimeringer i stedet for mavegreb.",
        "call": True,
    },
    {
        "title": "Forbrænding",
        "icon": "*",
        "color": (210, 100, 40),
        "tag": "ALVORLIG",
        "tag_color": ORANGE,
        "steps": [
            "Fjern personen fra varmekilden – sørg for din egen sikkerhed.",
            "Køl forbrændingen med køligt (ikke koldt) rindende vand i 20 minutter.",
            "Fjern tøj og smykker – MED MINDRE det hænger fast i huden.",
            "Dæk med en ren, fugtig forbinding eller plastikpose.",
            "Ring 1-1-2 ved store forbrændinger, i ansigtet eller på hænder.",
            "Giv IKKE smør, tandpasta eller is på forbrændingen.",
            "Hold personen varm for at undgå chok.",
        ],
        "tip": "20 minutters køling – ikke kortere! Det reducerer skaden markant.",
        "call": False,
    },
    {
        "title": "Kraftig blødning",
        "icon": "v",
        "color": DARKRED,
        "tag": "KRITISK",
        "tag_color": RED,
        "steps": [
            "Ring 1-1-2 ved livstruende blødning.",
            "Brug handsker hvis muligt – beskyt dig selv.",
            "Læg et rent klæde eller forbinding direkte på såret.",
            "Pres HÅRDT og kontinuerligt til direkte på såret.",
            "Hold trykket i mindst 10 minutter – løft ikke forbindingen.",
            "Læg ekstra lag oven på hvis forbindingen gennemblødes.",
            "Hæv det tilskadekomne lem over hjertehøjde hvis muligt.",
            "Ved amputerede dele: pak ind i fugtig klud, læg i plastikpose på is.",
        ],
        "tip": "Stop aldrig med at presse – vedvarende tryk er den vigtigste faktor.",
        "call": True,
    },
    {
        "title": "Brud / forstuvning",
        "icon": "#",
        "color": BLUE,
        "tag": "MODERAT",
        "tag_color": BLUE,
        "steps": [
            "Bevæg IKKE den skadede kropsdel unødigt.",
            "Understøt leddet eller knoglen i den stilling du finder den.",
            "Læg is eller en kold klud på (maks. 20 min) for at mindske hævelse.",
            "Bind forsigtigt med en elastikbandage – ikke for stramt.",
            "Hæv skadestedet over hjertehøjde hvis muligt.",
            "Ring 1-1-2 eller kør på skadestue ved mistanke om brud.",
            "Giv ingen mad eller drikke – personen kan have brug for bedøvelse.",
        ],
        "tip": "PRICE-reglen: Protection, Rest, Ice, Compression, Elevation.",
        "call": False,
    },
    {
        "title": "Bevidstløst barn",
        "icon": "o",
        "color": GREEN,
        "tag": "KRITISK",
        "tag_color": RED,
        "steps": [
            "Tjek reaktion – råb barnets navn og rør forsigtigt.",
            "Ring 1-1-2 – bed en anden ringe mens du yder hjælp.",
            "Åbn luftvejen: hæv hagen forsigtigt, tilbageBøj hovedet let.",
            "Tjek vejrtrækning i 10 sekunder.",
            "Giv 5 indledende indblæsninger – mund-til-mund-og-næse for småbørn.",
            "30 brystkomprimeringer med 2 fingre (spædbørn) eller 1 hånd (børn).",
            "Dybde: 4 cm spædbørn, 5 cm børn.",
            "Skift 30 komprimeringer og 2 indblæsninger til hjælp ankommer.",
        ],
        "tip": "Børns HLR: start med 5 indblæsninger – børn kvæles oftere end voksne.",
        "call": True,
    },
    {
        "title": "Forgiftning",
        "icon": "x",
        "color": (80, 150, 60),
        "tag": "AKUT",
        "tag_color": ORANGE,
        "steps": [
            "Ring Giftlinjen: 82 12 12 12 – åben hele døgnet.",
            "Fortæl hvad personen har indtaget, mængde og tidspunkt.",
            "Fremkald IKKE opkastning – det kan gøre skaden værre.",
            "Bevar emballage eller prøve til brug for lægerne.",
            "Hvis bevidstløs: læg i stabilt sideleje og ring 1-1-2.",
            "Kemisk forgiftning på hud: skyl med rigelig mængde vand i 20 min.",
            "Giftige dampe: get personen i frisk luft straks.",
        ],
        "tip": "Giftlinjen giver gratis rådgivning og vurderer alvorligheden for dig.",
        "call": False,
    },
]

# --- State ---
view = "menu"  # "menu" eller "detail"
selected = 0
scroll_offset = 0
anim_tick = 0
hover_idx = -1

CARD_W = 380
CARD_H = 100
COLS = 2
PAD = 28
TOP_BAR = 100

# --- Hjælpefunktioner ---
def wrap_text(text, font, max_w):
    words = text.split()
    lines, line = [], ""
    for w in words:
        test = (line + " " + w).strip()
        if font.size(test)[0] <= max_w:
            line = test
        else:
            if line:
                lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines

def draw_rounded_rect(surf, color, rect, r=14, border=0, border_color=None):
    pygame.draw.rect(surf, color, rect, border_radius=r)
    if border and border_color:
        pygame.draw.rect(surf, border_color, rect, border, border_radius=r)

def pulse(tick, speed=0.05):
    return 0.5 + 0.5 * math.sin(tick * speed)

# --- Draw menu ---
def draw_menu():
    global hover_idx
    screen.fill(LIGHT)

    # Top bar
    pygame.draw.rect(screen, RED, (0, 0, W, TOP_BAR))
    pygame.draw.rect(screen, DARKRED, (0, TOP_BAR - 4, W, 4))

    cross_x, cross_y = 44, 50
    p = pulse(anim_tick, 0.07)
    r = int(22 + p * 3)
    pygame.draw.circle(screen, WHITE, (cross_x, cross_y), r)
    pygame.draw.rect(screen, RED, (cross_x - 4, cross_y - 14, 8, 28), border_radius=3)
    pygame.draw.rect(screen, RED, (cross_x - 14, cross_y - 4, 28, 8), border_radius=3)

    t = font_title.render("FØRSTEHJÆLP", True, WHITE)
    screen.blit(t, (80, 28))
    sub = font_small.render("Vælg en situation herunder", True, (255, 210, 210))
    screen.blit(sub, (82, 68))

    em = font_small.render("Nødopkald: 1-1-2  |  Giftlinjen: 82 12 12 12", True, (255, 230, 230))
    screen.blit(em, (W - em.get_width() - 20, 40))

    mouse = pygame.mouse.get_pos()
    hover_idx = -1

    total_cards = len(situations)
    rows = math.ceil(total_cards / COLS)
    grid_w = COLS * CARD_W + (COLS - 1) * PAD
    grid_x = (W - grid_w) // 2
    grid_y = TOP_BAR + 24 + scroll_offset

    for i, sit in enumerate(situations):
        col = i % COLS
        row = i // COLS
        x = grid_x + col * (CARD_W + PAD)
        y = grid_y + row * (CARD_H + 16)
        rect = pygame.Rect(x, y, CARD_W, CARD_H)

        if rect.collidepoint(mouse):
            hover_idx = i
            bg = (255, 248, 248)
            shadow_col = (200, 180, 180)
        else:
            bg = CARD_BG
            shadow_col = (215, 210, 205)

        # Shadow
        shadow = pygame.Rect(x + 3, y + 4, CARD_W, CARD_H)
        draw_rounded_rect(screen, shadow_col, shadow, r=12)
        draw_rounded_rect(screen, bg, rect, r=12, border=2, border_color=sit["color"] if hover_idx == i else LGREY)

        # Color bar left
        pygame.draw.rect(screen, sit["color"], (x, y, 7, CARD_H), border_radius=12)

        # Tag
        tag_surf = font_tag.render(sit["tag"], True, WHITE)
        tag_rect = pygame.Rect(x + CARD_W - tag_surf.get_width() - 20, y + 10, tag_surf.get_width() + 12, 18)
        draw_rounded_rect(screen, sit["tag_color"], tag_rect, r=6)
        screen.blit(tag_surf, (tag_rect.x + 6, tag_rect.y + 2))

        # Icon
        icon = font_num.render(sit["icon"], True, sit["color"])
        screen.blit(icon, (x + 16, y + 30))

        # Title
        title_s = font_head.render(sit["title"], True, BLACK)
        screen.blit(title_s, (x + 60, y + 28))

        step_count = font_small.render(f"{len(sit['steps'])} trin", True, GREY)
        screen.blit(step_count, (x + 60, y + 58))

        arrow = font_body.render("→", True, sit["color"])
        screen.blit(arrow, (x + CARD_W - 28, y + CARD_H // 2 - 10))

    # Scroll hints
    total_h = rows * (CARD_H + 16)
    available = H - TOP_BAR - 24
    if total_h > available:
        hint = font_small.render("↑↓ Scroll med piletaster eller mus", True, LGREY)
        screen.blit(hint, (W // 2 - hint.get_width() // 2, H - 22))

    return grid_x, grid_y

# --- Draw detail ---
def draw_detail(sit):
    screen.fill((248, 244, 240))

    # Header
    hdr_h = 110
    pygame.draw.rect(screen, sit["color"], (0, 0, W, hdr_h))
    pygame.draw.rect(screen, BLACK, (0, hdr_h - 2, W, 2))

    icon_s = font_title.render(sit["icon"], True, WHITE)
    screen.blit(icon_s, (30, 28))
    title_s = font_title.render(sit["title"], True, WHITE)
    screen.blit(title_s, (90, 30))

    # Call badge
    if sit["call"]:
        badge = font_btn.render("  Ring 1-1-2  ", True, WHITE)
        br = pygame.Rect(W - badge.get_width() - 24, 36, badge.get_width(), 38)
        draw_rounded_rect(screen, DARKRED, br, r=10)
        screen.blit(badge, (br.x, br.y + 8))

    # Back button
    back_r = pygame.Rect(20, H - 58, 130, 38)
    mpos = pygame.mouse.get_pos()
    back_hover = back_r.collidepoint(mpos)
    draw_rounded_rect(screen, RED if back_hover else DARKRED, back_r, r=10)
    back_t = font_btn.render("← Tilbage", True, WHITE)
    screen.blit(back_t, (back_r.x + 16, back_r.y + 10))

    # Steps
    sx = 60
    sy = hdr_h + 20 + scroll_offset
    sw = W - sx - 40

    for i, step in enumerate(sit["steps"]):
        # Number circle
        num_r = pygame.Rect(sx - 44, sy, 32, 32)
        pygame.draw.circle(screen, sit["color"], num_r.center, 16)
        n_s = font_body.render(str(i + 1), True, WHITE)
        screen.blit(n_s, (num_r.centerx - n_s.get_width() // 2, num_r.centery - n_s.get_height() // 2))

        lines = wrap_text(step, font_body, sw)
        block_h = len(lines) * 22
        box_h = block_h + 16
        box_r = pygame.Rect(sx - 8, sy - 4, sw + 16, box_h)
        draw_rounded_rect(screen, WHITE, box_r, r=8, border=1, border_color=LGREY)

        for j, line in enumerate(lines):
            ls = font_body.render(line, True, (30, 30, 30))
            screen.blit(ls, (sx, sy + j * 22 + 6))

        # Connector line
        if i < len(sit["steps"]) - 1:
            lx = sx - 28
            pygame.draw.line(screen, LGREY, (lx, sy + 32), (lx, sy + box_h + 12), 2)

        sy += box_h + 20

    # Tip box
    tip_r = pygame.Rect(60, sy, W - 100, 0)
    tip_lines = wrap_text("TIP: " + sit["tip"], font_small, tip_r.width - 20)
    tip_r.height = len(tip_lines) * 20 + 20
    draw_rounded_rect(screen, (255, 248, 220), tip_r, r=10, border=1, border_color=(200, 180, 80))
    for j, line in enumerate(tip_lines):
        ts = font_small.render(line, True, (100, 80, 0))
        screen.blit(ts, (tip_r.x + 10, tip_r.y + 8 + j * 20))

    return back_r

# --- Scroll limits ---
def max_scroll_menu():
    rows = math.ceil(len(situations) / COLS)
    total_h = rows * (CARD_H + 16) + 60
    available = H - TOP_BAR - 24
    return max(0, total_h - available)

def max_scroll_detail(sit):
    total = 0
    for step in sit["steps"]:
        lines = wrap_text(step, font_body, W - 100)
        total += len(lines) * 22 + 36
    total += 100
    available = H - 130
    return max(0, total - available)

# --- Hovedløkke ---
back_rect = pygame.Rect(0, 0, 0, 0)
grid_x_ref, grid_y_ref = 0, 0

running = True
while running:
    anim_tick += 1
    dt = clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            break

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if view == "detail":
                    view = "menu"
                    scroll_offset = 0
                else:
                    running = False

            if event.key == pygame.K_DOWN:
                sit = situations[selected] if view == "detail" else None
                lim = max_scroll_detail(sit) if view == "detail" else max_scroll_menu()
                scroll_offset = max(-lim, scroll_offset - 30)
            if event.key == pygame.K_UP:
                scroll_offset = min(0, scroll_offset + 30)

        if event.type == pygame.MOUSEWHEEL:
            sit = situations[selected] if view == "detail" else None
            lim = max_scroll_detail(sit) if view == "detail" else max_scroll_menu()
            scroll_offset = max(-lim, min(0, scroll_offset + event.y * 25))

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mpos = pygame.mouse.get_pos()
            if view == "menu":
                rows_n = math.ceil(len(situations) / COLS)
                grid_w = COLS * CARD_W + (COLS - 1) * PAD
                gx = (W - grid_w) // 2
                for i, sit in enumerate(situations):
                    col = i % COLS
                    row = i // COLS
                    x = gx + col * (CARD_W + PAD)
                    y = TOP_BAR + 24 + scroll_offset + row * (CARD_H + 16)
                    rect = pygame.Rect(x, y, CARD_W, CARD_H)
                    if rect.collidepoint(mpos):
                        selected = i
                        view = "detail"
                        scroll_offset = 0
                        break
            elif view == "detail":
                if back_rect.collidepoint(mpos):
                    view = "menu"
                    scroll_offset = 0

    if view == "menu":
        draw_menu()
    elif view == "detail":
        back_rect = draw_detail(situations[selected])

    # Clip top (hide cards scrolling under header)
    if view == "menu":
        pygame.draw.rect(screen, RED, (0, 0, W, TOP_BAR))
        pygame.draw.rect(screen, DARKRED, (0, TOP_BAR - 4, W, 4))
        cross_x, cross_y = 44, 50
        p = pulse(anim_tick, 0.07)
        r = int(22 + p * 3)
        pygame.draw.circle(screen, WHITE, (cross_x, cross_y), r)
        pygame.draw.rect(screen, RED, (cross_x - 4, cross_y - 14, 8, 28), border_radius=3)
        pygame.draw.rect(screen, RED, (cross_x - 14, cross_y - 4, 28, 8), border_radius=3)
        t = font_title.render("FØRSTEHJÆLP", True, WHITE)
        screen.blit(t, (80, 28))
        sub = font_small.render("Vælg en situation herunder", True, (255, 210, 210))
        screen.blit(sub, (82, 68))
        em = font_small.render("Nødopkald: 1-1-2  |  Giftlinjen: 82 12 12 12", True, (255, 230, 230))
        screen.blit(em, (W - em.get_width() - 20, 40))

    pygame.display.flip()

pygame.quit()
sys.exit()
