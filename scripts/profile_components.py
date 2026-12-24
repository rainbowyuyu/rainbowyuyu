"""Rainbow Atelier v3: crisp vector pills, 3-pillar identity strip, badges, and Retina folios."""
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
    'physcast':      ('#26698a', '#8cd0e6', '#edf5f7', '#1d2b33', '#c4dde5', '#2f4856'),
    'omniforge':     ('#b85c22', '#f0b16c', '#faf1e4', '#30251c', '#ecd5b7', '#523e2c'),
    'wiscomper':     ('#6b529e', '#c9b4f2', '#f2eef9', '#272336', '#dbd1ee', '#433b5b'),
    'ai-engineer':   ('#2e6799', '#94c8f0', '#ebf2f9', '#1e2b38', '#c8ddef', '#31465c'),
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

def text(x, y, value, size=24, fill='#193039', weight=400, family=None, spacing=None):
    fam = f' font-family="{family}"' if family else ''
    sp = f' letter-spacing="{spacing}"' if spacing else ''
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}"{fam}{sp}>{escape(value)}</text>'

def lines(value, limit):
    return textwrap.wrap(value, limit, break_long_words=False) if re.search('[a-zA-Z]{4}', value) else [value[i:i+limit] for i in range(0, len(value), limit)]

def svg(w, h, label, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label, quote=True)}"><g font-family="{FONT}">{body}</g></svg>'

def identity_pillars(lang, theme, mobile=False):
    """Crisp 3-pillar prism spectrum strip introducing rainbow鱼's intersecting worlds."""
    dark = theme == 'dark'
    bg = '#1b252c' if dark else '#f6f2e8'
    border = '#2e3e47' if dark else '#dfd9c8'
    ink = '#f0f3ee' if dark else '#193039'
    muted = '#aec0c6' if dark else '#4c626a'
    items = [
        ('01', 'OCEAN WORLD & DIFFUSION', '海洋世界模型 · OceanForge × PhysCast' if lang == 'zh' else 'Ocean World & Diffusion Physics',
         '通用扩散物理引擎、海浪/台风/风场与跨尺度潜航' if lang == 'zh' else 'OceanForge.org & PhysCast multi-physics diffusion',
         '#8cd0e6' if dark else '#26698a'),
        ('02', 'COMPUTABLE ASSEMBLIES', '可计算构件 · 万象工坊 × 智算视界' if lang == 'zh' else 'Computable Assemblies & Agents',
         '三维构件编译、可打印性检验、有限元与拓扑优化' if lang == 'zh' else '3D assembly compilation, OmniForge & Wiscomper',
         '#f0b16c' if dark else '#b85c22'),
        ('03', 'COMPUTATIONAL WORLDS', '计算世界与前沿 · TENET × 开源生态' if lang == 'zh' else 'Computational Worlds & Science',
         '演化可执行思维、神经奇点、技能库与科学影像' if lang == 'zh' else 'TENET, Neural Acupoints, open skills & films',
         '#c9b4f2' if dark else '#6b529e'),
    ]
    if mobile:
        w, h = 640, 324
        body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="24" fill="{bg}" stroke="{border}" stroke-width="2"/>'
        for idx, (num, tag, title, desc, col) in enumerate(items):
            y = 20 + idx * 98
            if idx > 0:
                body += f'<line x1="28" y1="{y-8}" x2="{w-28}" y2="{y-8}" stroke="{border}" stroke-width="1.2"/>'
            body += f'<rect x="28" y="{y+6}" width="6" height="64" rx="3" fill="{col}"/>'
            body += text(48, y + 22, f'{num} · {tag}', 14, col, 700, spacing='1.5')
            body += text(48, y + 48, title, 22, ink, 700, family=SERIF if lang == 'zh' else FONT)
            body += text(48, y + 73, desc, 16, muted)
        return svg(w, h, 'Physical AI · Agentic Engineering · Visual Science', body)

    w, h = 1200, 134
    body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="24" fill="{bg}" stroke="{border}" stroke-width="2"/>'
    col_w = (w - 48) / 3
    for idx, (num, tag, title, desc, col) in enumerate(items):
        x = 28 + idx * col_w
        if idx > 0:
            body += f'<line x1="{x-12:.1f}" y1="26" x2="{x-12:.1f}" y2="{h-26}" stroke="{border}" stroke-width="1.2"/>'
        body += f'<rect x="{x:.1f}" y="26" width="40" height="4" rx="2" fill="{col}"/>'
        body += text(x, 52, f'{num} · {tag}', 13, col, 700, spacing='1.6')
        body += text(x, 82, title, 22, ink, 700, family=SERIF if lang == 'zh' else FONT)
        body += text(x, 108, desc, 15, muted)
    return svg(w, h, 'Physical AI · Agentic Engineering · Visual Science', body)

def research_ecosystem(lang, theme, mobile=False):
    """Unified poster-style architecture map linking Ocean World Model, Computable Assemblies & Computational Worlds."""
    dark = theme == 'dark'
    bg = '#172128' if dark else '#f8f4ea'
    card_bg = '#1f2b33' if dark else '#ffffff'
    base_bg = '#223039' if dark else '#efeae0'
    border = '#2f414b' if dark else '#ded7c6'
    ink = '#f0f3ee' if dark else '#193039'
    muted = '#aec0c6' if dark else '#4d636b'
    quiet = '#859ba3' if dark else '#6b7e84'
    c1 = '#8cd0e6' if dark else '#26698a'
    c2 = '#f0b16c' if dark else '#b85c22'
    c3 = '#c9b4f2' if dark else '#6b529e'
    c4 = '#94dac2' if dark else '#1f7266'
    zh = lang == 'zh'

    header = '研究体系与项目关联地图 · 一眼看懂我在做什么' if zh else 'RESEARCH ARCHITECTURE · HOW MY PROJECTS CONNECT'
    cols = [
        ('01 · 物理世界底座' if zh else '01 · PHYSICAL WORLD',
         '海洋世界模型与扩散物理' if zh else 'Ocean World & Diffusion Physics',
         c1,
         [('OceanForge (oceanforge.org)', '跨尺度海洋世界交互宣言与实景潜航' if zh else 'Interactive Ocean World Model showcase'),
          ('PhysCast · 私有源码' if zh else 'PhysCast · Private', '通用扩散物理引擎：风场/海浪/台风/多物理场' if zh else 'General diffusion engine: wind, waves, typhoons')]),
        ('02 · 工程与构件主干' if zh else '02 · ASSEMBLIES & AGENTS',
         '可计算构件与工程智能体' if zh else 'Computable Assemblies & Agents',
         c2,
         [('OmniForge · 万象工坊 (私有)' if zh else 'OmniForge · Private', '主控工作台 · 可打印构件 · FEM/拓扑优化' if zh else 'Host workbench · printability · FEM/topology'),
          ('Wiscomper · 智算视界 (开源)' if zh else 'Wiscomper · Open Source', '三维场景构件编译与交互可视化 (wiscomper.com)' if zh else '3D assembly compiler & visual world (wiscomper.com)')]),
        ('03 · 计算世界前沿' if zh else '03 · COMPUTATIONAL WORLDS',
         '演化思维与机理诊断' if zh else 'Executable Thought & Diagnostics',
         c3,
         [('TENET / Genesis · 私有' if zh else 'TENET / Genesis · Private', '演化可执行思维网络 · 权重分解与可复核重算' if zh else 'Evolving executable thought & reproducible audits'),
          ('Neural Acupoints · 私有' if zh else 'Neural Acupoints · Private', '基础模型非局部稳态奇点与概率演化诊断' if zh else 'Non-local control singularities & hallucination dynamics')]),
    ]
    base_title = '开源工具与科学表达底座 · OPEN TOOLS & SCIENCE COMMUNICATION' if zh else 'OPEN-SOURCE TOOLCHAIN & SCIENCE COMMUNICATION'
    base_items = ('rainbow-skill（工程与科研技能库） · ai_engineer（计算设计后端） · Manim Extend（动画组件） · AI 进化史 · B站硬核科普'
                  if zh else
                  'rainbow-skill (AI/research skills) · ai_engineer (FEM backend) · Manim Extend · Evolution of AI · Bilibili Science Films')

    if mobile:
        w, h = 640, 620
        body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="26" fill="{bg}" stroke="{border}" stroke-width="2"/>'
        body += text(28, 42, header, 16, quiet, 700, spacing='1.2')
        y = 62
        for tag, title, col, subs in cols:
            body += f'<rect x="24" y="{y}" width="{w-48}" height="140" rx="18" fill="{card_bg}" stroke="{border}" stroke-width="1.4"/>'
            body += f'<rect x="24" y="{y}" width="8" height="140" rx="4" fill="{col}"/>'
            body += text(46, y + 26, tag, 13, col, 700, spacing='1.2')
            body += text(46, y + 52, title, 21, ink, 700, family=SERIF if zh else FONT)
            for j, (sn, sd) in enumerate(subs):
                sy = y + 82 + j * 30
                body += text(46, sy, f'▸ {sn}', 14.5, ink, 600)
                body += text(46, sy + 16, sd, 12.5, muted)
            y += 152
        body += f'<rect x="24" y="{y+4}" width="{w-48}" height="82" rx="16" fill="{base_bg}" stroke="{border}" stroke-width="1.2"/>'
        body += f'<rect x="24" y="{y+4}" width="8" height="82" rx="4" fill="{c4}"/>'
        body += text(46, y + 28, base_title, 12.5, c4, 700, spacing='1.0')
        for i, ln in enumerate(lines(base_items, 38 if zh else 58)[:2]):
            body += text(46, y + 52 + i * 20, ln, 13, muted)
        return svg(w, h, header, body)

    w, h = 1200, 326
    body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="28" fill="{bg}" stroke="{border}" stroke-width="2"/>'
    body += text(34, 42, header, 14.5, quiet, 700, spacing='1.5')
    card_w = 356
    gap = 32
    start_x = 34
    for idx, (tag, title, col, subs) in enumerate(cols):
        x = start_x + idx * (card_w + gap)
        body += f'<rect x="{x}" y="60" width="{card_w}" height="176" rx="20" fill="{card_bg}" stroke="{border}" stroke-width="1.4"/>'
        body += f'<rect x="{x+20}" y="60" width="72" height="4" rx="2" fill="{col}"/>'
        body += text(x + 20, 86, tag, 12.5, col, 700, spacing='1.3')
        body += text(x + 20, 114, title, 20, ink, 700, family=SERIF if zh else FONT)
        for j, (sn, sd) in enumerate(subs):
            sy = 148 + j * 44
            body += text(x + 20, sy, f'▸ {sn}', 14.5, ink, 650)
            body += text(x + 32, sy + 20, sd, 12.5, muted)
        if idx < 2:
            ax = x + card_w + 5
            body += text(ax, 152, '⇄', 20, quiet, 700)
    # Bottom open-source & communication foundation bar
    body += f'<rect x="34" y="252" width="{w-68}" height="52" rx="16" fill="{base_bg}" stroke="{border}" stroke-width="1.2"/>'
    body += f'<rect x="34" y="252" width="8" height="52" rx="4" fill="{c4}"/>'
    body += text(54, 273, base_title, 12, c4, 700, spacing='1.2')
    body += text(54, 294, base_items, 13.5, muted)
    return svg(w, h, header, body)

def project_badge(p, index_label, theme):
    """Compact crisp project emblem + index + domain pill for live homepage spreads."""
    dark = theme == 'dark'
    a, b, bg, db, lb, dbr = COLOURS[p['slug']]
    accent = b if dark else a
    surface = db if dark else bg
    border = dbr if dark else lb
    mount = '#313d44' if dark else '#ffffff'
    tag = f"{index_label} · {p['tag'].replace(' × ', ' / ')}"
    w = max(196, int(round(80 + len(tag) * 10.4)))
    h = 46
    body = (
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="23" fill="{surface}" stroke="{border}" stroke-width="1.5"/>'
        f'<rect x="7" y="5" width="36" height="36" rx="11" fill="{mount}" stroke="{border}" stroke-width="1"/>'
        + logo(p['slug'], 11, 9, 28)
        + text(54, 29, tag, 14, accent, 700, spacing='1.4')
    )
    return svg(w, h, tag, body)

def pill_button(label, theme, icon='arrow', primary=False, slug=None):
    """Sleek horizontal editorial pill button (crisp, compact, single-row friendly)."""
    dark = theme == 'dark'
    if slug and slug in COLOURS:
        a, b, bg, db, lb, dbr = COLOURS[slug]
        accent = b if dark else a
        fill = accent if primary else (db if dark else bg)
        stroke = accent if primary else (dbr if dark else lb)
        ink = (db if dark else '#ffffff') if primary else ('#eff3ee' if dark else '#193039')
    else:
        accent = '#94dac2' if dark else '#1f7266'
        fill = accent if primary else ('#1f2c33' if dark else '#f4f0e5')
        stroke = accent if primary else ('#344750' if dark else '#d8d3c3')
        ink = ('#132a24' if dark else '#ffffff') if primary else ('#e6f0ec' if dark else '#193039')
    name = {'arrow': 'compass', 'code': 'github', 'book': 'notebook', 'play': 'film',
            'leaf': 'fish', 'tools': 'toolbox', 'archive': 'archive', 'status': 'activity'}.get(icon, icon)
    vis_len = sum(1.72 if ord(ch) > 127 else 0.96 for ch in label)
    w = max(122, int(round(58 + vis_len * 10.2)))
    h = 44
    body = (
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="22" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        + painted_icon(name, 11, 8, 28)
        + text(46, 28, label, 15.5, ink, 650)
    )
    return svg(w, h, label, body)

def project_card(p, lang, theme, mobile=False):
    """Retina-crisp static SVG project card (preserved for component compatibility & fallback)."""
    dark = theme == 'dark'
    a, b, bg, db, lb, dbr = COLOURS[p['slug']]
    accent = b if dark else a
    surface = db if dark else bg
    border = dbr if dark else lb
    ink = '#eff3ee' if dark else '#193039'
    muted = '#b7c6c9' if dark else '#4d636b'
    has_flow = p['slug'] in FLOW_SLUGS
    title = p['en'] if lang == 'en' else p['name']
    title = {'rainbow鱼 · Science Studio': 'Science Studio', 'rainbow鱼 · 科普工作台': 'rainbow鱼 · 科普工作台'}.get(title, title)
    subtitle = p['title'] if lang == 'en' else p['zh']
    status_short = ('Private source' if not p['repo'] else 'Open source') if lang == 'en' else ('源码私有' if not p['repo'] else '开源项目')
    cta = ('Explore project' if has_flow else 'Explore / fold') if lang == 'en' else ('查看项目' if has_flow else '展开项目介绍')

    if mobile:
        body = f'<rect x="1.5" y="1.5" width="637" height="717" rx="30" fill="{surface}" stroke="{border}" stroke-width="2"/>'
        body += framed_art(p['slug'], 30, 28, 580, 326, radius=22, frame_stroke=border, clip_id=f'm_{p["slug"]}')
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
        btn_w = 248
        body += f'<rect x="34" y="630" width="{btn_w}" height="56" rx="28" fill="{accent}"/>'
        body += text(60, 666, cta, 24, db if dark else '#ffffff', 650)
        body += text(34 + btn_w + 22, 666, status_short, 23, muted)
        return svg(640, 720, title + ' — ' + subtitle, body)

    body = f'<rect x="1.5" y="1.5" width="1197" height="453" rx="30" fill="{surface}" stroke="{border}" stroke-width="2"/>'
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
    btn_w = 216
    body += f'<rect x="44" y="362" width="{btn_w}" height="52" rx="26" fill="{accent}"/>'
    body += text(72, 395, cta, 19, db if dark else '#ffffff', 650)
    body += text(44 + btn_w + 22, 395, status_short, 18, muted)
    body += framed_art(p['slug'], 586, 66, 576, 324, radius=22, frame_stroke=border, clip_id=f'd_{p["slug"]}')
    return svg(1200, 456, title + ' — ' + subtitle, body)

def skill_card(s, lang, theme, mobile=False):
    dark = theme == 'dark'
    ink = '#eff3ee' if dark else '#193039'
    muted = '#b7c6c9' if dark else '#4d636b'
    bg = '#1c262d' if dark else '#f5f1e6'
    border = '#2f4048' if dark else '#dcd6c6'
    w, h = (640, 688) if mobile else (1120, 344)
    cols = 3 if mobile else len(s['tools'])
    step = (w - 56) / cols
    body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="28" fill="{bg}" stroke="{border}" stroke-width="2"/>'
    body += text(36, 56, s['en'] if lang == 'en' else s['zh'], 34 if mobile else 30, ink, 700, family=SERIF if lang == 'zh' else FONT)
    for i, line in enumerate(lines(s['en_desc'] if lang == 'en' else s['desc'], 42 if mobile and lang == 'en' else 23 if mobile else 90)):
        body += text(36, 96 + i * 30, line, 24 if mobile else 20, muted)
    body += brush_divider(34, 132 if mobile else 110, w - 68, 18)
    for i, tool in enumerate(s['tools']):
        x = 28 + (i % cols) * step
        y = (172 if mobile else 144) + (i // cols) * 234
        size = 136 if mobile else 114
        cx = x + step / 2
        body += painted_icon(TOOL_ICONS[tool], cx - size / 2, y, size)
        names = tool.split(' / ') if ' / ' in tool else tool.split(' ') if mobile and tool == 'After Effects' else [tool]
        for j, name in enumerate(names):
            body += text(cx, y + size + 32 + j * 30, name, 27 if mobile else 21, ink, 600).replace('<text ', '<text text-anchor="middle" ', 1)
    return svg(w, h, (s['en'] if lang == 'en' else s['zh']) + ' · ' + ', '.join(s['tools']), body)

def button(label, theme, accent='#1f7266', width=204, icon='arrow'):
    return pill_button(label, theme, icon=icon)

def generate():
    OUT.mkdir(exist_ok=True)
    projects = json.loads((ROOT / 'assets/catalog/projects.json').read_text(encoding='utf-8'))
    for theme in ('light', 'dark'):
        for lang in ('zh', 'en'):
            for mobile in (False, True):
                suffix = '-mobile' if mobile else ''
                (OUT / f'identity-pillars-{lang}{suffix}-{theme}.svg').write_text(
                    identity_pillars(lang, theme, mobile), encoding='utf-8')
                (OUT / f'ecosystem-{lang}{suffix}-{theme}.svg').write_text(
                    research_ecosystem(lang, theme, mobile), encoding='utf-8')
                for p in projects:
                    (OUT / f'project-{p["slug"]}-{lang}{suffix}-{theme}.svg').write_text(
                        project_card(p, lang, theme, mobile), encoding='utf-8')
                for s in SKILLS:
                    (OUT / f'skills-{s["id"]}-{lang}{suffix}-{theme}.svg').write_text(
                        skill_card(s, lang, theme, mobile), encoding='utf-8')
        for idx, p in enumerate(projects, 1):
            (OUT / f'badge-{p["slug"]}-{theme}.svg').write_text(
                project_badge(p, f'{idx:02d}', theme), encoding='utf-8')
    print('Generated identity strips, project badges, 56 project folios and 24 tool shelves.')

if __name__ == '__main__':
    generate()
