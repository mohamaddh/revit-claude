"""Draw every illustration of the Revit x Claude guide (md.ai.architecture).

    python docs/make_images.py            # writes docs/images/*.svg and assets/banner.svg
"""
import pathlib
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "docs" / "images"
IMG.mkdir(parents=True, exist_ok=True)
(ROOT / "assets").mkdir(parents=True, exist_ok=True)

BRAND = "md.ai.architecture"
# light "paper" palette
BG, GRID = "#F4F1EA", "#1A1A1A"
CARD, BAR, EDGE = "#FFFFFF", "#ECE7DC", "#D8D2C5"
INK, MUTED = "#141414", "#6B665C"
BLUE, YEL, OK = "#2F5BEA", "#FFD43B", "#1E9E55"
DARK, DARKTX = "#111111", "#F2F2F2"
AR = "'Segoe UI','Noto Sans Arabic','Geeza Pro',Tahoma,Arial,sans-serif"
MONO = "Consolas,'SF Mono',Menlo,monospace"
W, H = 1200, 640


def t(x, y, s, size=20, fill=INK, weight=400, rtl=True, anchor="start", mono=False):
    fam = MONO if mono else AR
    d = 'direction="rtl" unicode-bidi="embed"' if rtl else 'direction="ltr"'
    sp = ' xml:space="preserve" style="white-space:pre"' if mono else ""
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {d}{sp}>{escape(s)}</text>')


def rect(x, y, w, h, fill=CARD, stroke=None, rx=12, sw=2, dash=None):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    if dash:
        s += f' stroke-dasharray="{dash}"'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{s}/>'


def line(x1, y1, x2, y2, color=INK, w=2, dash=None, op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" stroke-opacity="{op}"{d}/>'


def hl(x, y, w, h):
    return rect(x - 6, y - 6, w + 12, h + 12, fill="none", stroke=BLUE, rx=12, sw=3, dash="8 6")


def badge(cx, cy, n, r=18):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{YEL}" stroke="{INK}" stroke-width="2"/>'
            + t(cx, cy + 7, str(n), size=19, fill=INK, weight=800, rtl=False, anchor="middle"))


def arrow(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BLUE}" stroke-width="3" '
            f'stroke-dasharray="6 8" stroke-linecap="round" marker-end="url(#ah)"/>')


def window(x, y, w, h, title="", dark=False):
    body = DARK if dark else CARD
    out = [rect(x, y, w, h, fill=body, stroke=EDGE if not dark else DARK, rx=14),
           f'<path d="M{x} {y+14} a14 14 0 0 1 14 -14 L{x+w-14} {y} a14 14 0 0 1 14 14 L{x+w} {y+38} L{x} {y+38} z" fill="{"#262626" if dark else BAR}"/>']
    for i, c in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        out.append(f'<circle cx="{x+22+i*20}" cy="{y+19}" r="6" fill="{c}"/>')
    if title:
        out.append(t(x + w / 2, y + 25, title, size=14, fill="#9A9A9A" if dark else MUTED, rtl=False, anchor="middle"))
    return "".join(out)


def button(x, y, w, h, label, primary=True, size=18):
    fill, col = (BLUE, "#FFFFFF") if primary else (BAR, INK)
    return rect(x, y, w, h, fill=fill, rx=h / 2) + t(x + w / 2, y + h / 2 + size * 0.36, label, size=size,
                                                     fill=col, weight=700, rtl=False, anchor="middle")


DEFS = f'''<defs>
<pattern id="g" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0L0 0L0 36" fill="none" stroke="{GRID}" stroke-opacity=".07"/></pattern>
<marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{BLUE}"/></marker>
</defs>'''


def frame(name, body, title, eyebrow="", subtitle="", num=None):
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(title)}">',
         DEFS, rect(0, 0, W, H, fill=BG, rx=24), rect(0, 0, W, H, fill="url(#g)", rx=24)]
    tx = W - 48
    if num is not None:
        p.append(f'<circle cx="{W-74}" cy="70" r="30" fill="{YEL}" stroke="{INK}" stroke-width="2.5"/>')
        p.append(t(W - 74, 81, str(num), size=30, weight=800, rtl=False, anchor="middle"))
        tx = W - 122
    if eyebrow:
        p.append(t(tx, 40, eyebrow, size=16, fill=BLUE, weight=800))
    p.append(rect(tx - 110, 82, 110, 12, fill=YEL, rx=3))
    p.append(t(tx, 86, title, size=34, weight=800))
    if subtitle:
        p.append(t(tx, 120, subtitle, size=18, fill=MUTED))
    p.append(body)
    p.append(t(40, H - 24, BRAND, size=15, fill=INK, rtl=False, weight=800))
    p.append(t(W - 40, H - 24, "Revit × Claude", size=15, fill=MUTED, rtl=False, anchor="end"))
    p.append("</svg>")
    (IMG / f"{name}.svg").write_text("".join(p), encoding="utf-8")


W1 = "الطريقة 1 · Claude بيركّب عنك"
W2 = "الطريقة 2 · بإيدك"

# ---------------------------------------------------------------- 01 big picture
def node(cx, label, sub, icon, key=False):
    x, y = cx - 115, 220
    s = rect(x, y, 230, 200, fill=YEL if key else CARD, stroke=INK if key else EDGE, rx=18, sw=2.5 if key else 2)
    s += t(cx, y + 78, icon, size=46, rtl=False, anchor="middle")
    s += t(cx, y + 130, label, size=26, weight=800, anchor="middle")
    s += t(cx, y + 166, sub, size=17, fill=INK if key else MUTED, anchor="middle")
    return s


b = node(1030, "إنت", "بتكتب طلبك بالعربي", "👤")
b += node(730, "Claude", "بيفهم وبيخطط", "🧠")
b += node(430, "MCP server", "حلقة الوصل", "🔌", key=True)
b += node(130, "Revit", "بينفذ على الموديل", "🏛️")
for x in (915, 615, 315):
    b += arrow(x, 320, x - 70, 320)
b += t(600, 490, "بتكتب الطلب لـ Claude، والسيرفر بيترجمه لأوامر جوا Revit", size=22, anchor="middle", weight=700)
b += t(600, 530, "المربع الأصفر هو يلي رح نركّبه سوا", size=17, fill=MUTED, anchor="middle")
frame("01-big-picture", b, "كيف بيشتغل الربط؟", "الفكرة ببساطة", "أربع حلقات، وإنت بس بتحكي مع وحدة منها")

# ---------------------------------------------------------------- 02 two ways
def card(x, head, sub, bullets, time, note, star=False):
    s = rect(x, 150, 520, 410, fill=CARD, stroke=INK if star else EDGE, rx=20, sw=2.5 if star else 2)
    if star:
        s += rect(x + 30, 132, 150, 36, fill=YEL, stroke=INK, rx=18, sw=2) + t(x + 105, 157, "⭐ الأسرع", size=18, weight=800, anchor="middle")
    s += t(x + 490, 210, head, size=30, weight=800)
    s += t(x + 490, 248, sub, size=20, fill=BLUE, weight=700)
    for i, bl in enumerate(bullets):
        s += f'<circle cx="{x+482}" cy="{292+i*44}" r="5" fill="{INK}"/>'
        s += t(x + 465, 299 + i * 44, bl, size=20)
    s += rect(x + 30, 448, 460, 2, fill=EDGE, rx=1)
    s += t(x + 490, 490, time, size=22, weight=800)
    s += t(x + 490, 528, note, size=16, fill=MUTED)
    return s


b = card(640, "الطريقة 1", "Claude بيركّب عنك",
         ["رسالة وحدة بتلصقها", "Claude بينزّل وبيرتّب الملفات", "إنت بتقرا وبتوافق بس"],
         "⏱ تقريباً 5 دقايق", "بتحتاج Claude Code (اشتراك Pro أو أعلى)", star=True)
b += card(60, "الطريقة 2", "بإيدك خطوة بخطوة",
          ["Node.js", "ملفات الإضافة بمجلد Revit", "سطرين بإعدادات Claude"],
          "⏱ تقريباً 15 دقيقة", "بتمشي مع أي اشتراك بـ Claude")
frame("02-two-ways", b, "اختار طريقتك", "طريقتين، ونفس النتيجة", "بالطريقتين، أول شي بتنزّل Claude على الكمبيوتر")

# ---------------------------------------------------------------- 03 download Claude (common)
b = window(160, 150, 880, 420, "")
b += rect(330, 160, 540, 30, fill=BG, rx=15) + t(600, 181, "claude.ai/download", size=17, fill=BLUE, rtl=False, anchor="middle", mono=True)
b += hl(330, 160, 540, 30) + badge(895, 175, 1)
b += t(600, 290, "Download Claude", size=42, weight=800, rtl=False, anchor="middle")
b += t(600, 330, "for Windows", size=20, fill=MUTED, rtl=False, anchor="middle")
b += button(440, 375, 320, 58, "Download for Windows", size=20) + hl(440, 375, 320, 58) + badge(795, 404, 2)
b += t(600, 490, "افتح الملف يلي نزل، ركّب البرنامج، وسجّل دخول بحسابك", size=20, anchor="middle")
b += badge(858, 482, 3)
frame("03-download-claude", b, "نزّل Claude على الكمبيوتر", "قبل أي طريقة", "هاد المكان يلي رح تحكي فيه مع Revit")

# ---------------------------------------------------------------- 04 way 1
b = window(60, 150, 1080, 430, "Claude")
b += button(570, 198, 110, 40, "Chat", primary=False) + button(700, 198, 110, 40, "Code") + hl(700, 198, 110, 40) + badge(835, 218, 1)
b += rect(110, 262, 980, 148, fill=BG, stroke=EDGE, rx=14)
lines = ["ركّبلي سيرفر MCP تبع Revit على جهازي من هالرابط،", "واتبع خطوات الـ README تبعه خطوة خطوة:",
         "github.com/mcp-servers-for-revit/mcp-servers-for-revit", "نسخة الـ Revit عندي هي: 2025"]
for i, ln in enumerate(lines):
    link = i == 2
    b += t(1065 if not link else 1065, 296 + i * 32, ln, size=17 if link else 19, fill=BLUE if link else INK,
           rtl=not link, mono=link, anchor="end" if link else "start")
b += hl(110, 262, 980, 148) + badge(1110, 336, 2)
b += rect(110, 435, 640, 120, fill=BAR, rx=14)
b += t(725, 475, "Claude بدو يشغّل أمر على جهازك. بتوافق؟", size=19, weight=700)
b += t(725, 510, "إذا الأمر مش واضح، اسأله: «شو بيعمل هاد؟»", size=16, fill=MUTED)
b += button(140, 455, 110, 40, "Allow") + rect(270, 455, 110, 40, fill=CARD, stroke=EDGE, rx=20) + t(325, 482, "Deny", size=18, weight=700, rtl=False, anchor="middle")
b += hl(140, 455, 110, 40) + badge(120, 435, 3)
b += t(1090, 482, "① افتح تبويب Code", size=19, weight=700)
b += t(1090, 514, "② الصق الرسالة", size=19, weight=700)
b += t(1090, 546, "③ وافق على الأوامر", size=19, weight=700)
frame("04-way1-claude-code", b, "خلّي Claude يركّب عنك", W1, "من نفس تطبيق Claude، تبويب Code")

# ---------------------------------------------------------------- 05 way 2 overview
steps = [("نزّل Node.js", "البرنامج يلي بيشغّل السيرفر", "⬇️"),
         ("حط الإضافة بمجلد Revit", "ملف ZIP من صفحة المشروع", "📦"),
         ("افتح ملف إعدادات Claude", "Settings ← Developer", "⚙️"),
         ("الصق الإعدادات واحفظ", "سطرين جاهزين للنسخ", "📋"),
         ("شغّل Revit وفعّل الإضافة", "Always Load ثم Save", "🏛️"),
         ("سكّر Claude وجرّب", "أول سؤال لـ Revit", "✅")]
b = ""
for i, (a, c, ic) in enumerate(steps):
    col, row = i % 2, i // 2
    x = 620 - col * 560 + 0
    x = 630 if col == 0 else 70
    y = 160 + row * 140
    b += rect(x, y, 500, 118, fill=CARD, stroke=EDGE, rx=16)
    b += f'<circle cx="{x+452}" cy="{y+59}" r="26" fill="{YEL}" stroke="{INK}" stroke-width="2"/>'
    b += t(x + 452, y + 69, str(i + 1), size=24, weight=800, rtl=False, anchor="middle")
    b += t(x + 405, y + 52, a, size=22, weight=800)
    b += t(x + 405, y + 86, c, size=16, fill=MUTED)
    b += t(x + 50, y + 72, ic, size=30, rtl=False, anchor="middle")
frame("05-way2-steps", b, "خطوات الطريقة التانية", W2, "6 خطوات، ولكل خطوة صورة تحت")

# ---------------------------------------------------------------- 06 Node.js
b = window(620, 160, 520, 390, "nodejs.org")
b += t(880, 270, "Node.js", size=44, weight=800, rtl=False, anchor="middle", fill=OK)
b += t(880, 308, "Run JavaScript Everywhere", size=18, fill=MUTED, rtl=False, anchor="middle")
b += button(720, 350, 320, 56, "Download Node.js (LTS)", size=19) + hl(720, 350, 320, 56) + badge(1065, 378, "أ")
b += t(880, 465, "ركّبه وكبس Next لحد ما يخلص", size=19, anchor="middle")
b += window(60, 160, 520, 390, "Command Prompt", dark=True)
b += t(90, 245, "C:\\> node -v", size=24, fill=DARKTX, rtl=False, mono=True)
b += t(90, 292, "v22.11.0", size=24, fill="#4ADE80", rtl=False, mono=True)
b += rect(78, 212, 262, 96, fill="none", stroke=YEL, rx=12, sw=3, dash="8 6") + badge(365, 260, "ب")
b += t(550, 400, "طلعلك رقم؟ يعني Node.js جاهز ✅", size=20, weight=700, fill=DARKTX)
b += t(550, 440, "ما طلع؟ سكّر الشاشة السودا وافتحها،", size=17, fill="#B5B5B5")
b += t(550, 470, "وإذا لسا، أعد تشغيل الكمبيوتر", size=17, fill="#B5B5B5")
b += arrow(610, 350, 590, 350)
frame("06-install-nodejs", b, "نزّل Node.js", W2 + " · الخطوة 1", "بدونه السيرفر ما بيشتغل", num=1)

# ---------------------------------------------------------------- 07 plugin folder
b = rect(830, 160, 320, 390, fill=CARD, stroke=EDGE, rx=18) + badge(1125, 185, "أ")
b += rect(935, 215, 110, 130, fill=YEL, stroke=INK, rx=10, sw=2) + t(990, 290, "ZIP", size=30, weight=800, rtl=False, anchor="middle")
b += t(990, 378, "...-Revit2025.zip", size=16, fill=BLUE, rtl=False, anchor="middle", mono=True)
b += t(1120, 420, "كليك يمين على الملف", size=18)
b += button(905, 442, 170, 42, "Extract All", size=17) + hl(905, 442, 170, 42)
b += t(1120, 525, "نزّل الملف يلي فيه سنة نسختك", size=15, fill=MUTED)
b += arrow(820, 355, 790, 355)
b += rect(445, 160, 335, 390, fill=CARD, stroke=EDGE, rx=18) + badge(755, 185, "ب")
b += t(755, 235, "كبس Win + R سوا", size=20, weight=700)
b += window(470, 262, 285, 170, "Run")
b += rect(485, 322, 255, 36, fill=BG, stroke=EDGE, rx=6) + t(492, 346, "%AppData%\\Autodesk\\Revit\\Addins", size=12, fill=BLUE, rtl=False, mono=True)
b += hl(485, 322, 255, 36) + button(650, 382, 90, 34, "OK", size=16)
b += t(755, 480, "الصق المسار وكبس Enter", size=18)
b += arrow(435, 355, 405, 355)
b += rect(50, 160, 345, 390, fill=CARD, stroke=EDGE, rx=18) + badge(370, 185, "ج")
b += rect(75, 210, 295, 34, fill=BG, stroke=EDGE, rx=6) + t(85, 233, "...\\Revit\\Addins\\2025\\", size=15, fill=BLUE, rtl=False, mono=True)
b += rect(75, 262, 295, 50, fill=BAR, rx=8) + t(350, 294, "📄 ملف بامتداد addin", size=19)
b += rect(75, 322, 295, 50, fill=BAR, rx=8) + t(350, 354, "📁 مجلد الإضافة", size=19)
b += hl(75, 262, 295, 110)
b += t(370, 420, "افتح مجلد سنتك (مثلاً 2025)", size=17)
b += t(370, 452, "ومش موجود؟ اعمله بنفس الرقم", size=15, fill=MUTED)
b += t(370, 497, "الصق كل محتويات الـ ZIP هون", size=17, weight=800, fill=BLUE)
frame("07-plugin-folder", b, "حط الإضافة بمجلد Revit", W2 + " · الخطوة 2", "من صفحة Releases تبع المشروع", num=2)

# ---------------------------------------------------------------- 08 edit config
b = window(110, 150, 980, 420, "Settings")
b += rect(830, 188, 260, 382, fill=BAR, rx=0)
for i, item in enumerate(["General", "Account", "Privacy", "Developer"]):
    y = 220 + i * 56
    on = item == "Developer"
    if on:
        b += rect(845, y - 8, 230, 44, fill=BLUE, rx=10) + hl(845, y - 8, 230, 44) + badge(1100, y + 14, 2)
    b += t(870, y + 22, item, size=20, fill="#FFFFFF" if on else INK, rtl=False, weight=700 if on else 400)
b += t(780, 250, "Local MCP servers", size=26, weight=800, rtl=False, anchor="end")
b += t(780, 288, "Manage MCP servers on this computer", size=17, fill=MUTED, rtl=False, anchor="end")
b += button(560, 325, 220, 50, "Edit Config", size=19) + hl(560, 325, 220, 50) + badge(540, 350, 3)
b += t(780, 440, "بيفتحلك ملف اسمه:", size=19)
b += t(780, 478, "claude_desktop_config.json", size=19, fill=BLUE, rtl=False, anchor="end", mono=True)
b += rect(150, 410, 330, 130, fill=YEL, stroke=INK, rx=12, sw=2)
b += badge(470, 410, 1)
b += t(455, 448, "من القائمة فوق بتطبيق Claude:", size=17, weight=800)
b += t(455, 484, "☰ ← File ← Settings", size=17, rtl=False, anchor="end")
b += t(455, 520, "مش من الإعدادات جوا المحادثة", size=15)
frame("08-edit-config", b, "افتح ملف إعدادات Claude", W2 + " · الخطوة 3", "Settings ← Developer ← Edit Config", num=3)

# ---------------------------------------------------------------- 09 paste config
b = window(60, 150, 760, 430, "claude_desktop_config.json", dark=True)
code = ['{', '  "mcpServers": {', '    "mcp-server-for-revit": {', '      "command": "cmd",',
        '      "args": ["/c", "npx", "-y", "mcp-server-for-revit"]', '    }', '  }', '}']
for i, ln in enumerate(code):
    b += t(90, 225 + i * 40, ln, size=19, fill=DARKTX, rtl=False, mono=True)
cw = 10.25


def yhl(x, y, w, h):
    return rect(x - 6, y - 6, w + 12, h + 12, fill="none", stroke=YEL, rx=10, sw=3, dash="8 6")


b += yhl(90 + 4 * cw, 284, 22 * cw, 28) + badge(90 + 26 * cw + 42, 298, 1)
b += yhl(90 + 17 * cw, 324, 5 * cw, 28) + badge(90 + 22 * cw + 42, 338, 2)
b += yhl(90 + 34 * cw, 364, 22 * cw, 28) + badge(90 + 56 * cw + 42, 378, 3)
notes = [("1", "اسمه جوا Claude", "فيك تغيّره إذا بدك"),
         ("2", "مين بيشغّله", "cmd بتفتح npx"),
         ("3", "اسم السيرفر", "انسخه حرف بحرف")]
for i, (n, a, c) in enumerate(notes):
    y = 195 + i * 105
    b += badge(1110, y + 10, n) + t(1080, y + 18, a, size=21, weight=800) + t(1080, y + 52, c, size=16, fill=MUTED)
b += rect(850, 515, 290, 54, fill=YEL, stroke=INK, rx=12, sw=2) + t(1120, 550, "واحفظ بـ Ctrl + S", size=20, weight=800)
frame("09-paste-config", b, "الصق الإعدادات واحفظ", W2 + " · الخطوة 4", "في سيرفرات تانية بالملف؟ خليها وزيد هاد جنبها", num=4)

# ---------------------------------------------------------------- 10 Revit
b = window(60, 150, 1080, 430, "Autodesk Revit 2025")
x = 80
for tb in ["Architecture", "Structure", "Systems", "Insert", "View", "mcp-servers-for-revit"]:
    wdt = 14 + len(tb) * 10
    on = tb.startswith("mcp")
    if on:
        b += rect(x - 6, 196, wdt + 12, 34, fill=BLUE, rx=8) + hl(x - 6, 196, wdt + 12, 34) + badge(x + wdt + 30, 213, 2)
    b += t(x, 219, tb, size=16, fill="#FFFFFF" if on else MUTED, rtl=False, weight=700 if on else 400)
    x += wdt + 26
b += rect(60, 238, 1080, 90, fill=BAR, rx=0)
b += rect(700, 250, 110, 66, fill=CARD, stroke=BLUE, rx=10) + t(755, 278, "⚙", size=24, rtl=False, anchor="middle") + t(755, 306, "Settings", size=15, rtl=False, anchor="middle")
b += hl(700, 250, 110, 66) + badge(830, 283, 3)
b += window(90, 350, 420, 205, "Security - Unsigned Add-In")
b += t(480, 425, "Revit بيسألك عن إضافة جديدة", size=18)
b += button(110, 475, 170, 40, "Always Load", size=16) + hl(110, 475, 170, 40) + badge(300, 495, 1)
b += window(660, 350, 450, 205, "Settings")
for i, lab in enumerate(["أوامر القراءة", "أوامر الرسم والتعديل"]):
    y = 415 + i * 40
    b += rect(1060, y - 18, 22, 22, fill=OK if i == 0 else CARD, stroke=OK, rx=5) + t(1045, y, lab, size=17)
b += button(690, 500, 120, 40, "Save", size=17) + hl(690, 500, 120, 40) + badge(830, 520, 4)
b += t(1080, 525, "بلّش بالقراءة بس", size=15, fill=BLUE, weight=700)
frame("10-revit-setup", b, "شغّل Revit وفعّل الإضافة", W2 + " · الخطوة 5", "بتعملها مرة وحدة، بأول تشغيل", num=5)

# ---------------------------------------------------------------- 11 quit & test
b = rect(640, 160, 500, 390, fill=CARD, stroke=EDGE, rx=18) + badge(1115, 185, "أ")
b += t(1100, 228, "سكّر Claude نهائياً", size=22, weight=800)
b += t(1100, 260, "زر الـ X لحاله ما بيكفي", size=17, fill=MUTED)
b += rect(680, 470, 420, 50, fill=DARK, rx=8)
for i, ic in enumerate(["🔊", "📶", "✳"]):
    b += t(1000 - i * 50, 503, ic, size=22, rtl=False, anchor="middle", fill="#FFFFFF")
b += t(1080, 503, "12:30", size=16, fill="#B5B5B5", rtl=False, anchor="end")
b += hl(875, 478, 50, 36)
b += rect(800, 290, 200, 150, fill=CARD, stroke=INK, rx=10)
for i, it in enumerate(["Show Claude", "Settings", "Quit"]):
    y = 330 + i * 42
    if it == "Quit":
        b += rect(810, y - 26, 180, 36, fill=BLUE, rx=6) + hl(810, y - 26, 180, 36)
    b += t(825, y, it, size=17, fill="#FFFFFF" if it == "Quit" else INK, rtl=False, weight=700 if it == "Quit" else 400)
b += t(780, 330, "كليك يمين", size=16, fill=BLUE, weight=700)
b += t(780, 355, "على أيقونة", size=16, fill=BLUE, weight=700)
b += t(780, 380, "Claude", size=16, fill=BLUE, weight=700)
b += arrow(630, 355, 600, 355)
b += window(60, 160, 530, 390, "Claude")
b += rect(230, 212, 340, 70, fill=BAR, rx=14)
b += t(550, 242, "What can you do in Revit?", size=16, rtl=False, anchor="end")
b += t(550, 267, "List your tools.", size=16, rtl=False, anchor="end")
b += rect(80, 300, 420, 160, fill=BG, stroke=EDGE, rx=14)
b += t(480, 335, "عندي أدوات لـ Revit بتقدر:", size=17, weight=800)
for i, ln in enumerate(["• تقرا معلومات العناصر والطوابق", "• تعمل جدران وعناصر جديدة", "• تحدد عناصر وتغيّر خصائصها"]):
    b += t(480, 370 + i * 30, ln, size=16, fill=MUTED)
b += rect(80, 478, 420, 50, fill=YEL, stroke=INK, rx=12, sw=2) + t(290, 511, "الربط شغّال ✅", size=21, weight=800, anchor="middle")
b += badge(565, 185, "ب")
frame("11-restart-and-test", b, "سكّر Claude وافتحه وجرّب", W2 + " · الخطوة 6", "خلّي Revit مفتوح ومعه مشروع", num=6)

# ---------------------------------------------------------------- banner
bw, bh = 1280, 380
p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{bw}" height="{bh}" viewBox="0 0 {bw} {bh}" role="img" aria-label="Revit x Claude">',
     DEFS, rect(0, 0, bw, bh, fill=BG, rx=28), rect(0, 0, bw, bh, fill="url(#g)", rx=28)]
bx, by = 90, 40
L = lambda x1, y1, x2, y2, **k: line(bx + x1, by + y1, bx + x2, by + y2, **k)
# ground + body + roof
p.append(L(-20, 270, 460, 270, w=3))
for a in [(40, 270, 40, 70), (40, 70, 200, 10), (200, 10, 360, 70), (360, 70, 360, 270),
          (360, 270, 360, 150), (360, 150, 440, 150), (440, 150, 440, 270)]:
    p.append(L(*a, w=2.5))
for fy in (136, 202):
    p.append(L(40, fy, 360, fy, w=1.5, dash="4 6", op=.5))
for wx in (80, 170, 260):
    for wy in (88, 152, 218):
        if (wx, wy) != (170, 218):
            p.append(rect(bx + wx, by + wy, 40, 32, fill=CARD, stroke=INK, rx=3, sw=2))
p.append(rect(bx + 178, by + 222, 44, 48, fill=YEL, stroke=INK, rx=3, sw=2))
# width dimension 12.40
p.append(L(40, 300, 360, 300, w=1.5, color=BLUE))
for xx in (40, 360):
    p.append(L(xx - 6, 306, xx + 6, 294, w=2, color=BLUE))
    p.append(L(xx, 276, xx, 308, w=1, color=BLUE))
p.append(t(bx + 200, by + 294, "12.40", size=15, fill=BLUE, rtl=False, anchor="middle", mono=True, weight=700))
# level markers on the right side
for yy, lab in ((202, "+3.20"), (136, "+6.40"), (70, "+9.60")):
    p.append(L(470, yy, 500, yy, w=1.5, color=BLUE))
    p.append(f'<path d="M{bx+478} {by+yy} L{bx+486} {by+yy-9} L{bx+470} {by+yy-9} z" fill="{BLUE}"/>')
    p.append(t(bx + 506, by + yy + 5, lab, size=14, fill=BLUE, rtl=False, mono=True, weight=700))
# text
p.append(rect(bw - 312, 52, 252, 42, fill=INK, rx=21))
p.append(t(bw - 186, 80, BRAND, size=18, fill="#FFFFFF", weight=800, rtl=False, anchor="middle"))
p.append(rect(bw - 330, 158, 272, 30, fill=YEL, rx=4))
p.append(t(bw - 60, 182, "Revit × Claude", size=74, weight=800, rtl=False, anchor="end"))
p.append(t(bw - 60, 250, "دليل الربط خطوة بخطوة، بالعربي", size=34, weight=800, fill=BLUE))
p.append(t(bw - 60, 302, "ويندوز · طريقتين · صورة لكل خطوة", size=22, fill=MUTED))
p.append("</svg>")
(ROOT / "assets" / "banner.svg").write_text("".join(p), encoding="utf-8")
print("images written to", IMG)
