import pathlib, re, yaml, math
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = ROOT / 'content'
STATIC = ROOT / 'static'

INTER = '/usr/share/fonts/truetype/inter-vf/InterVariable.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
MONO_B = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'

SEC = {
    'htb': ('HTB', 'Hack The Box', '#9fef00', 'HACK THE BOX'),
    'tryhackme': ('THM', 'TryHackMe', '#2dd4bf', 'TRYHACKME'),
    'portswigger': ('PSW', 'PortSwigger', '#fb923c', 'PORTSWIGGER'),
    'wiz': ('WIZ', 'Wiz Masterclass', '#a78bfa', 'WIZ MASTERCLASS'),
    'hacker101': ('H101', 'Hacker101', '#f472b6', 'HACKER101'),
    'picoctf': ('PICO', 'picoCTF', '#4ade80', 'PICOCTF'),
    'proving-grounds': ('PG', 'OffSec Proving Grounds', '#facc15', 'PROVING GROUNDS'),
    'overthewire': ('OTW', 'OverTheWire', '#60a5fa', 'OVERTHEWIRE'),
    'oreapi': ('API', 'oreAPI', '#f59e0b', 'OREAPI'),
    'ctf': ('CTF', 'CTF', '#e879f9', 'CTF'),
    'articles': ('ART', 'Articles', '#6aa9f5', 'ARTICLE'),
    'cheatsheets': ('REF', 'Cheatsheets', '#34d399', 'CHEATSHEET'),
}

def font(size, weight='Bold', mono=False):
    if mono:
        return ImageFont.truetype(MONO_B, size)
    f = ImageFont.truetype(INTER, size)
    try:
        f.set_variation_by_name(weight.encode())
    except Exception:
        pass
    return f

def hex_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def wrap(draw, text, fnt, max_width, max_lines=3):
    words = text.split()
    lines = []
    cur = ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    # if remaining words overflow, add ellipsis to last line
    used = ' '.join(lines)
    if len(used.split()) < len(words) and lines:
        last = lines[-1]
        while draw.textlength(last + '…', font=fnt) > max_width and len(last) > 1:
            last = last[:-1].rstrip()
        lines[-1] = last + '…'
    return lines

def truncate(draw, text, fnt, max_width):
    if draw.textlength(text, font=fnt) <= max_width:
        return text
    while text and draw.textlength(text + '…', font=fnt) > max_width:
        text = text[:-1]
    return text.rstrip() + '…'

def glow(base_size, accent, center, radii=(520, 360, 220), alpha=14):
    layer = Image.new('RGBA', base_size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center
    col = hex_rgb(accent)
    for i, r in enumerate(radii):
        a = alpha if i == 0 else alpha + i * 8
        d.ellipse([cx - r, cy - r * 0.75, cx + r, cy + r * 0.75], fill=col + (a,))
    return layer

def strip_prefix(title):
    for p in ['HTB: ', 'TryHackMe: ', 'PortSwigger: ', 'Wiz Masterclass: ', 'Hacker101: ', 'picoCTF: ', 'Proving Grounds: ', 'OverTheWire: ', 'oreAPI: ']:
        if title.startswith(p):
            return title[len(p):]
    return title

def make_thumb(sec, slug, title, subtitle, date_year, out):
    W = H = 400
    short, label, accent, _ = SEC[sec]
    accent_rgb = hex_rgb(accent)
    img = Image.new('RGB', (W, H), '#191919')
    img = Image.alpha_composite(img.convert('RGBA'), glow((W, H), accent, (380, 5), radii=(260, 170, 90), alpha=22)).convert('RGB')
    d = ImageDraw.Draw(img)

    # platform badge
    badge_f = font(20, mono=True)
    tw = d.textlength(short, font=badge_f)
    pad_x, pad_y = 14, 9
    bx, by = 34, 32
    d.rounded_rectangle([bx, by, bx + tw + pad_x * 2, by + 24 + pad_y * 2], radius=8, fill=accent_rgb)
    d.text((bx + pad_x, by + pad_y - 2), short, font=badge_f, fill='#161616')

    # year top right
    yf = font(15, mono=True)
    yr = str(date_year or '')
    if yr:
        d.text((W - 34 - d.textlength(yr, font=yf), by + 10), yr, font=yf, fill='#7c7c7c')

    # subtitle at bottom
    sf = font(14, mono=True)
    sub = subtitle.strip() if subtitle else label
    sub = truncate(d, sub, sf, 332)
    sub_y = H - 34 - 14
    d.text((34, sub_y), sub, font=sf, fill='#a3a3a3')

    # title
    name = strip_prefix(title)
    size = 54
    max_w = 332
    while True:
        tf = font(size)
        lines = wrap(d, name, tf, max_w, max_lines=3)
        line_h = int(size * 1.16)
        total_h = line_h * len(lines)
        available = sub_y - 26 - 110
        fits_width = all(d.textlength(l, font=tf) <= max_w for l in lines)
        if (fits_width and total_h <= available) or size <= 26:
            break
        size -= 2

    y = sub_y - 18 - total_h
    for line in lines:
        d.text((34, y), line, font=tf, fill='#f1f1f1')
        y += line_h

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, optimize=True)

def make_og(sec, slug, title, subtitle, date_str, out):
    W, H = 1200, 630
    short, label, accent, kicker_name = SEC[sec]
    accent_rgb = hex_rgb(accent)
    img = Image.new('RGB', (W, H), '#1d1d1d')
    img = Image.alpha_composite(img.convert('RGBA'), glow((W, H), accent, (1090, -30), radii=(560, 380, 220), alpha=18)).convert('RGB')
    d = ImageDraw.Draw(img)

    # top: mark + kicker
    mx, my, ms = 78, 62, 58
    d.rounded_rectangle([mx, my, mx + ms, my + ms], radius=13, fill=accent_rgb)
    mark_f = font(32, mono=True)
    tw = d.textlength('J', font=mark_f)
    d.text((mx + (ms - tw) / 2, my + 8), 'J', font=mark_f, fill='#151515')
    kf = font(17, mono=True)
    kicker = f'// {kicker_name} · WRITEUP' if kicker_name not in ('ARTICLE', 'CHEATSHEET') else f'// {kicker_name}'
    d.text((mx + ms + 20, my + 19), kicker, font=kf, fill=accent_rgb)

    # title
    size = 74
    while True:
        tf = font(size)
        lines = wrap(d, title, tf, 1032, max_lines=3)
        line_h = int(size * 1.1)
        total_h = line_h * len(lines)
        fits_width = all(d.textlength(l, font=tf) <= 1032 for l in lines)
        if (fits_width and total_h <= 300) or size <= 40:
            break
        size -= 2

    # place title block roughly centered above subtitle
    sub_f = font(28, 'Medium')
    sub_lines = wrap(d, subtitle, sub_f, 1032, max_lines=2) if subtitle else []
    sub_line_h = 36
    sub_h = sub_line_h * len(sub_lines)
    block_h = total_h + (26 + sub_h if sub_lines else 0)
    y0 = max(170, int((H - 40 - block_h) / 2) + 6)
    y = y0
    for line in lines:
        d.text((78, y), line, font=tf, fill='#f0f0f0')
        y += line_h
    if sub_lines:
        y += 22
        for line in sub_lines:
            d.text((78, y), line, font=sub_f, fill='#b5b5b5')
            y += sub_line_h

    # bottom
    d.line([(78, 540), (W - 78, 540)], fill='#383838', width=1)
    bf = font(18, mono=True)
    d.text((78, 562), 'jundy.pw', font=bf, fill=accent_rgb)
    dstr = date_str or ''
    d.text((W - 78 - d.textlength(dstr, font=bf), 562), dstr, font=bf, fill='#999999')

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, optimize=True)

def load_post(f):
    s = f.read_text(encoding='utf-8')
    fm = s.split('---', 2)[1]
    meta = yaml.safe_load(fm) or {}
    date = meta.get('date')
    if hasattr(date, 'strftime'):
        date_str = date.strftime('%b %-d, %Y')
        year = date.year
    else:
        m = re.match(r'(\d{4})-(\d{2})-(\d{2})', str(date or ''))
        year = int(m.group(1)) if m else ''
        months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
        date_str = f"{months[int(m.group(2))-1]} {int(m.group(3))}, {m.group(1)}" if m else ''
    return meta, date_str, year

count = 0
for sec in SEC:
    secdir = CONTENT / sec
    if not secdir.exists():
        continue
    for f in sorted(secdir.glob('*.md')):
        if f.name == '_index.md':
            continue
        meta, date_str, year = load_post(f)
        title = str(meta.get('title', f.stem))
        subtitle = str(meta.get('subtitle', '') or '')
        slug = f.stem
        make_thumb(sec, slug, title, subtitle, year, STATIC / 'thumbs' / sec / f'{slug}.png')
        make_og(sec, slug, title, subtitle, date_str, STATIC / 'og' / sec / f'{slug}.png')
        count += 1
print('generated images for', count, 'posts')

# Default OG image
def make_default_og(out):
    W, H = 1200, 630
    accent = '#6aa9f5'
    accent_rgb = hex_rgb(accent)
    img = Image.new('RGB', (W, H), '#1d1d1d')
    img = Image.alpha_composite(img.convert('RGBA'), glow((W, H), accent, (1080, -20), radii=(560, 380, 220), alpha=18)).convert('RGB')
    d = ImageDraw.Draw(img)
    mx, my, ms = 78, 62, 58
    d.rounded_rectangle([mx, my, mx + ms, my + ms], radius=13, fill=accent_rgb)
    mark_f = font(32, mono=True)
    tw = d.textlength('J', font=mark_f)
    d.text((mx + (ms - tw) / 2, my + 8), 'J', font=mark_f, fill='#151515')
    kf = font(17, mono=True)
    d.text((mx + ms + 20, my + 19), '// OFFENSIVE SECURITY · APPLICATION SECURITY', font=kf, fill=accent_rgb)
    tf = font(150)
    d.text((74, 164), 'Jundy', font=tf, fill='#f0f0f0')
    sub_f = font(32, 'Medium')
    d.text((78, 376), 'Offensive Security Engineer · VAPT · Writeups', font=sub_f, fill='#b5b5b5')
    d.line([(78, 540), (W - 78, 540)], fill='#383838', width=1)
    bf = font(18, mono=True)
    d.text((78, 562), 'Web · API · Network · Mobile · Active Directory', font=bf, fill='#999999')
    d.text((W - 78 - d.textlength('jundy.pw', font=bf), 562), 'jundy.pw', font=bf, fill=accent_rgb)
    img.save(out, optimize=True)

make_default_og(STATIC / 'og.png')
print('default og regenerated')
