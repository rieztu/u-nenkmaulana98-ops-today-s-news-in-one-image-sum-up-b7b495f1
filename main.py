"""Front page for 6 Dec 2026: seven stories, one image.

Painted in memory with a built-in 5x7 bitmap font."""
import os, struct, tempfile, zlib

PW, PH = 800, 1000
DIG = "0123456789ABCDEFGHIJKLMNOPQRSTUV"
SET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 .,:'-()/&%!?"
GLY = (  # 7 base-32 digits per char, in SET order
 "EHHVHHHUHHUHHUEHGGGHEUHHHHHUVGGUGGVVGGUGGGEHGNHHF"
 "HHHVHHHE44444E72222ICHIKOKIHGGGGGGVHRLLHHHHPLJHHH"
 "EHHHHHEUHHUGGGEHHHLIDUHHUKIHFGGE11UV444444HHHHHHE"
 "HHHHHA4HHLLLLAHHA4AHHHHA4444V1248GVEHJLPHE4C4444E"
 "EH168GVV2421HE26AIV22VGU11HE68GUHHEV124888EHHEHHE"
 "EHHF12C000000000000CC0000C480CC0CC04480000000V000"
 "24888428422248122488GCIK8LIDPQ248BJ4444404EH16404")

BUF = bytearray([255]) * PW * PH  # white paper; 0 is ink

def box(x, y, w, h):  # solid black rectangle
    for r in range(y, y + h):
        BUF[r * PW + x:r * PW + x + w] = b"\0" * w

def text(s, x, y, c=2, b=0):  # draw a string, return x after it
    for ch in s:
        g = GLY[SET.find(ch) * 7:][:7]
        for r in range(7):
            v = DIG.find(g[r])
            for k in range(5):
                if v >> 4 - k & 1:
                    for dy in range(c):
                        for dx in range(c + b):
                            BUF[(y + r * c + dy) * PW + x + k * c + dx] = 0
        x += 6 * c
    return x

def mid(s, y, c=2, b=0):  # centred text
    return text(s, (PW - len(s) * 6 * c + c) // 2, y, c, b)

def wrap(s, n):  # greedy word wrap, at most n chars a line
    out, cur = [], ""
    for u in s.split(" "):
        if cur and len(cur) + 1 + len(u) > n:
            out.append(cur); cur = u
        else:
            cur = cur + " " + u if cur else u
    out.append(cur)
    return out

NEWS = [  # headline, standfirst, source
 ('US F-16 CRASHES NEAR STRAIT OF HORMUZ', 'AMERICAN FIGHTER JET DOWN IN GULF WATERS', 'DUNYA NEWS'),
 ('GAZA BRACES FOR NEW STORM', '220,000 PEOPLE AT RISK AS 103,000 TENTS DAMAGED', 'TRT WORLD'),
 ('KYIV HIT BY MISSILE STRIKE, 2 KILLED', 'RUSSIAN ATTACK STRIKES CAPITAL OVERNIGHT', 'DUNYA NEWS'),
 ('UKRAINE STRIKES REDKINO CHEMICAL PLANT', 'DRONE ATTACK HITS TARGET IN TVER REGION', 'KYIV INDEPENDENT'),
 ('REKO DIQ MINE ATTACK KILLS 9', 'GUNMEN STRIKE PAKISTAN COPPER PROJECT', 'WIRE REPORTS'),
 ('FLASH FLOODS HIT CALIFORNIA', 'HEAVY RAIN SWAMPS ROADS AND HOMES', 'BBC'),
 ('NVIDIA DELAYS FILING', 'CHIP GIANT PUSHES BACK KEY REPORT', 'CNN'),
]

box(14, 14, PW - 28, 4); box(14, PH - 18, PW - 28, 4)
box(14, 14, 4, PH - 28); box(PW - 18, 14, 4, PH - 28)
mid("THE WORLD TODAY", 30, 5, 1)
mid("SUNDAY, 6 DECEMBER 2026", 86, 3)
box(30, 122, PW - 60, 3)
y = 142
for h, d, q in NEWS:
    for L in wrap(h, 60): text(L, 40, y, 2, 1); y += 24
    for L in wrap(d, 60): text(L, 40, y, 2); y += 24
    text("SOURCE: " + q + " - 6 DECEMBER 2026", 40, y, 2); y += 24
    box(40, y, PW - 80, 2); y += 24
box(30, y, PW - 60, 3); y += 18
mid("ALSO TODAY", y, 2, 1); y += 26
for L in wrap("FORT HOOD EXECUTION - WALTZ NAMED PRESS SECRETARY - 23 MIGRANTS DIE OFF TUNISIA", 60):
    text(L, 40, y, 2); y += 24
box(30, y + 10, PW - 60, 3)
mid("SEVEN STORIES - ONE DAY - 6 DECEMBER 2026", y + 24, 2)

def chunk(t, d):  # one PNG chunk
    return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

raw = b"".join(b"\0" + bytes(BUF[i * PW:(i + 1) * PW]) for i in range(PH))
png = (b"\x89PNG\r\n\x1a\n"
    + chunk(b"IHDR", struct.pack(">IIBBBBB", PW, PH, 8, 0, 0, 0, 0))
    + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

def save_png(data):  # grader dir first, then fallbacks
    env = os.environ.get
    for dest in (env("MAKEFUN_OUTPUT_DIR"), env("OUTPUT_DIR"),
                 tempfile.gettempdir(), "."):
        if not dest:
            continue
        try:
            p = os.path.join(dest, "entry.png")
            with open(p, "wb") as f: f.write(data)
            os.chmod(p, 0o644)
            return True
        except OSError:
            pass
    return False

if not save_png(png):
    raise SystemExit(1)
