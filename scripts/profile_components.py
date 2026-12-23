"""Rainbow Atelier: shared, editable artwork for the profile component system."""
from pathlib import Path
from html import escape
import base64, json, re, textwrap
from handpainted_icons import TOOL_ICONS, painted_icon, brush_divider

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/components'
FONT = 'Segoe UI,PingFang SC,Microsoft YaHei,Arial,sans-serif'
SERIF = 'Noto Serif SC,Songti SC,Georgia,serif'
FLOW_SLUGS = {'physcast', 'omniforge', 'wiscomper'}

# (light_accent, dark_accent, light_surface, dark_surface, light_border, dark_border)
COLOURS = {
    'physcast':      ('#26698a', '#8cd0e6', '#edf5f7', '#1d2b33', '#c8dfe6', '#2e4653'),
    'omniforge':     ('#b85c22', '#f0b16c', '#faf1e4', '#30251c', '#ecd6ba', '#4e3c2b'),
    'wiscomper':     ('#6b529e', '#c9b4f2', '#f2eef9', '#272336', '#dbd2ee', '#403857'),
    'ai-engineer':   ('#2e6799', '#94c8f0', '#ebf2f9', '#1e2b38', '#c9ddef', '#31465c'),
    'ai-revolution': ('#9d5a34', '#ebb489', '#f9efe5', '#342721', '#e9d4c0', '#503c32'),
    'science-studio':('#287663', '#96dcc4', '#eaf5f0', '#1d302a', '#c6e2d7', '#2f4d43'),
    'manim':         ('#437a51', '#acd49a', '#eff6ec', '#233025', '#d0e3ca', '#374c3a'),
}

SKILLS = [
    dict(id='research', zh='研究与计算', en='Research & computing', art='physcast',
         desc='从观测与模型，到可以检查的证据。', en_desc='From observations and models to inspectable evidence.',
         tools=['Python', 'PyTorch', 'MATLAB', 'OpenFAST / FAST.Farm', 'LaTeX'], more=['C', 'C++']),
    dict(id='engineering', zh='工程与构建', en='Engineering & building', art='omniforge',
         desc='让工具协作，让想法成为可运行的作品。', en_desc='Bringing tools together to make ideas run.',
         tools=['TypeScript', 'Three.js', 'Docker', 'Git', 'MySQL'], more=['Java', 'GitHub', 'Markdown']),
    dict(id='creation', zh='影像与表达', en='Motion & storytelling', art='science-studio',
         desc='用图像、动画和故事解释复杂问题。', en_desc='Explaining complex ideas through images and motion.',
         tools=['Manim', 'Blender', 'Photoshop', 'Premiere', 'After Effects'], more=['Audition']),
]

def uri(path):
    p = ROOT / path
    mime = {'.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.svg': 'image/svg+xml'}[p.suffix]
    return 'data:' + mime + ';base64,' + base64.b64encode(p.read_bytes()).decode('ascii')

def framed_art(name, x, y, w, h, radius=20, frame_stroke='#d6dfd8', clip_id='artclip'):
    jpg = ROOT / 'assets/components/illustrations' / f'{name}.jpg'
    rel = f'assets/components/illustrations/{name}.jpg' if jpg.exists() else f'assets/components/illustrations/{name}.png'
    return (
        f'<defs><clipPath id="{clip_id}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}"/></clipPath></defs>'
        f'<rect x="{x-3}" y="{y-3}" width="{w+6}" height="{h+6}" rx="{radius+3}" fill="{frame_stroke}" opacity="0.38"/>'
        f'<image x="{x}" y="{y}" width="{w}" height="{h}" clip-path="url(#{clip_id})" '
        f'preserveAspectRatio="xMidYMid slice" href="{uri(rel)}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="none" stroke="{frame_stroke}" stroke-width="1.6"/>'
    )

def logo(slug, x, y, size):
    path = ROOT / 'assets/projects' / f'{slug}.svg'
    if not path.exists():
        bitmap = ROOT / 'assets/projects' / f'{slug}.png'
        return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="{uri(bitmap.relative_to(ROOT))}"/>' if bitmap.exists() else ''
    raw = path.read_text(encoding='utf-8')
    raw = re.sub(r'<\?xml[^>]*>', '', raw)
    if 'viewBox="0 0 80 80"' in raw:
        raw = re.sub(r'<svg\b[^>]*>', f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 80 80">', raw, count=1)
    else:
        raw = re.sub(r'<svg\b([^>]*)>', lambda m: '<svg ' + re.sub(r'\b(?:width|height)="[^"]*"', '', m.group(1)) + f' x="{x}" y="{y}" width="{size}" height="{size}">', raw, count=1)
    return raw

def text(x, y, value, size=24, fill='#1f353d', weight=400, family=None, spacing=None):
    fam = f' font-family="{family}"' if family else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}"{fam}{sp}>{escape(value)}</text>'

def lines(value, limit):
    return textwrap.wrap(value, limit, break_long_words=False) if re.search('[a-zA-Z]{4}', value) else [value[i:i+limit] for i in range(0, len(value), limit)]

def svg(w, h, label, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label, quote=True)}"><g font-family="{FONT}">{body}</g></svg>'

def project_card(p, lang, theme, mobile=False):
    dark = theme == 'dark'
    a, b, bg, db, lb, dbr = COLOURS[p['slug']]
    accent = b if dark else a
    surface = db if dark else bg
    border = dbr if dark else lb
    ink = '#eff3ee' if dark else '#1b313a'
    muted = '#b7c6c9' if dark else '#4d636b'
    has_flow = p['slug'] in FLOW_SLUGS
    title = p['en'] if lang == 'en' else p['name']
    title = {'rainbow鱼 · Science Studio': 'Science Studio', 'rainbow鱼 · 科普工作台': 'rainbow鱼 · 科普工作台'}.get(title, title)
    subtitle = p['title'] if lang == 'en' else p['zh']
    status_short = ('Private source' if not p['repo'] else 'Open source') if lang == 'en' else ('源码私有' if not p['repo'] else '开源项目')
    cta = ('Watch & explore' if has_flow else 'Explore / fold') if lang == 'en' else ('展开看动态介绍' if has_flow else '展开项目介绍')

    if mobile:
        body = f'<rect x="1.5" y="1.5" width="637" height="717" rx="30" fill="{surface}" stroke="{border}" stroke-width="2"/>'
        body += framed_art(p['slug'], 30, 28, 580, 326, radius=22, frame_stroke=border, clip_id=f'm_{p["slug"]}')
        if has_flow:
            pill_bg = '#1b262ccc' if dark else '#faf6ebe6'
            body += f'<rect x="46" y="44" width="126" height="34" rx="17" fill="{pill_bg}" stroke="{accent}" stroke-width="1.2"/>'
            body += f'<circle cx="64" cy="61" r="4.5" fill="{accent}"/>'
            body += text(78, 67, 'FLOW LIVE', 14, ink, 700, spacing='1.2')
        mount = '#334048' if dark else '#ffffff'
        body += f'<rect x="34" y="382" width="46" height="46" rx="13" fill="{mount}" stroke="{border}" stroke-width="1"/>'
        body += logo(p['slug'], 39, 387, 36)
        body += text(94, 412, p['tag'].replace(' × ', ' / '), 18, accent, 650, spacing='1.4')
        title_lines = lines(title, 24 if lang == 'en' else 17)
        for i, line in enumerate(title_lines):
            body += text(34, 474 + i * 44, line, 38, ink, 700, family=SERIF if lang == 'zh' else FONT)
        y = 528 if len(title_lines) == 1 else 564
        for i, line in enumerate(lines(subtitle, 34 if lang == 'en' else 19)):
            body += text(34, y + i * 36, line, 26, muted)
        btn_w = 278 if has_flow else 258
        body += f'<rect x="34" y="630" width="{btn_w}" height="56" rx="28" fill="{accent}"/>'
        body += text(58, 666, cta, 24, db if dark else '#ffffff', 650)
        body += painted_icon('expand', 34 + btn_w - 44, 641, 34)
        body += text(34 + btn_w + 22, 666, status_short, 23, muted)
        return svg(640, 720, title + ' — ' + subtitle, body)

    # Desktop 1200 x 456 editorial museum folio
    body = f'<rect x="1.5" y="1.5" width="1197" height="453" rx="30" fill="{surface}" stroke="{border}" stroke-width="2"/>'
    # Delicate left spectrum/accent accent line
    body += f'<rect x="44" y="42" width="48" height="4" rx="2" fill="{accent}"/>'
    mount = '#313d44' if dark else '#ffffff'
    body += f'<rect x="44" y="66" width="52" height="52" rx="14" fill="{mount}" stroke="{border}" stroke-width="1.2"/>'
    body += logo(p['slug'], 50, 72, 40)
    body += text(112, 99, p['tag'].replace(' × ', ' / '), 16, accent, 700, spacing='1.6')

    title_lines = lines(title, 25 if lang == 'en' else 18)
    tsize = 42 if len(title) > 18 else 48
    for i, line in enumerate(title_lines):
        body += text(44, 184 + i * 50, line, tsize, ink, 700, family=SERIF if lang == 'zh' else FONT)
    y = 242 if len(title_lines) == 1 else 284
    for i, line in enumerate(lines(subtitle, 38 if lang == 'en' else 21)):
        body += text(46, y + i * 34, line, 23, muted)

    btn_w = 240 if has_flow else 216
    body += f'<rect x="44" y="362" width="{btn_w}" height="52" rx="26" fill="{accent}"/>'
    body += text(68, 395, cta, 19, db if dark else '#ffffff', 650)
    body += painted_icon('expand', 44 + btn_w - 40, 374, 28)
    body += text(44 + btn_w + 22, 395, status_short, 18, muted)

    # Right 16:9 Cinema Plate (576 x 324 — exact 16:9 zero-crop beauty!)
    body += framed_art(p['slug'], 586, 66, 576, 324, radius=22, frame_stroke=border, clip_id=f'd_{p["slug"]}')
    if has_flow:
        pill_bg = '#1b262cd9' if dark else '#faf6ebea'
        body += f'<rect x="604" y="82" width="122" height="32" rx="16" fill="{pill_bg}" stroke="{accent}" stroke-width="1.2"/>'
        body += f'<circle cx="621" cy="98" r="4" fill="{accent}"/>'
        body += text(634, 103, 'FLOW LIVE', 13, ink, 700, spacing='1.2')
    return svg(1200, 456, title + ' — ' + subtitle, body)

def skill_card(s, lang, theme, mobile=False):
    dark = theme == 'dark'
    ink = '#eff3ee' if dark else '#1b313a'
    muted = '#b7c6c9' if dark else '#4d636b'
    bg = '#1e292f' if dark else '#f5f1e6'
    border = '#32444a' if dark else '#dcd7c9'
    w, h = (640, 688) if mobile else (1120, 348)
    cols = 3 if mobile else len(s['tools'])
    step = (w - 56) / cols
    body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="28" fill="{bg}" stroke="{border}" stroke-width="2"/>'
    body += text(36, 58, s['en'] if lang == 'en' else s['zh'], 34 if mobile else 31, ink, 700, family=SERIF if lang == 'zh' else FONT)
    for i, line in enumerate(lines(s['en_desc'] if lang == 'en' else s['desc'], 42 if mobile and lang == 'en' else 23 if mobile else 90)):
        body += text(36, 98 + i * 30, line, 24 if mobile else 21, muted)
    body += brush_divider(34, 134 if mobile else 112, w - 68, 20)
    for i, tool in enumerate(s['tools']):
        x = 28 + (i % cols) * step
        y = (172 if mobile else 146) + (i // cols) * 234
        size = 138 if mobile else 118
        cx = x + step / 2
        body += painted_icon(TOOL_ICONS[tool], cx - size / 2, y, size)
        names = tool.split(' / ') if ' / ' in tool else tool.split(' ') if mobile and tool == 'After Effects' else [tool]
        for j, name in enumerate(names):
            body += text(cx, y + size + 32 + j * 30, name, 27 if mobile else 22, ink, 600).replace('<text ', '<text text-anchor="middle" ', 1)
    return svg(w, h, (s['en'] if lang == 'en' else s['zh']) + ' · ' + ', '.join(s['tools']), body)

def button(label, theme, accent='#1f7266', width=204, icon='arrow'):
    dark = theme == 'dark'
    bg = '#202e32' if dark else '#f4f1e8'
    border = '#354b4d' if dark else '#d8d8cc'
    ink = '#e2efe9' if dark else '#1d4c45'
    name = {'arrow': 'compass', 'code': 'github', 'book': 'notebook', 'play': 'film',
            'leaf': 'fish', 'tools': 'toolbox', 'archive': 'archive', 'status': 'activity'}.get(icon, icon)
    body = (
        f'<rect x="2" y="2" width="{width-4}" height="118" rx="22" fill="{bg}" stroke="{border}" stroke-width="1.8"/>'
        + painted_icon(name, width / 2 - 32, 12, 64)
        + text(width / 2, 102, label, 19, ink, 650).replace('<text ', '<text text-anchor="middle" ', 1)
    )
    return svg(width, 122, label, body)

def generate():
    OUT.mkdir(exist_ok=True)
    projects = json.loads((ROOT / 'assets/catalog/projects.json').read_text(encoding='utf-8'))
    for theme in ('light', 'dark'):
        for lang in ('zh', 'en'):
            for mobile in (False, True):
                suffix = '-mobile' if mobile else ''
                for p in projects:
                    (OUT / f'project-{p["slug"]}-{lang}{suffix}-{theme}.svg').write_text(
                        project_card(p, lang, theme, mobile), encoding='utf-8')
                for s in SKILLS:
                    (OUT / f'skills-{s["id"]}-{lang}{suffix}-{theme}.svg').write_text(
                        skill_card(s, lang, theme, mobile), encoding='utf-8')
    print('Generated 56 project folios and 24 tool shelves.')

if __name__ == '__main__':
    generate()
