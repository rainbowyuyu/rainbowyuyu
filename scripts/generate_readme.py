"""Generate synchronized GitHub profiles featuring 4 living Flow spreads + illustrated Atelier closing."""
from pathlib import Path
from html import escape
import json
from profile_components import SKILLS, pill_button, generate, svg, text, lines, skill_card
from handpainted_icons import painted_icon, brush_divider
from studio_banner import write_static_banners

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets/components'
SITE = 'https://rainbowyuyu.github.io/rainbowyuyu/'
RAW = 'https://cdn.oceanforge.org/'
VER = 'cf-v7'
PROJECTS = json.loads((ROOT / 'assets/catalog/projects.json').read_text(encoding='utf-8'))

WORKFLOW_STEPS = {
    'physcast':      ('观测 · 约束 · 扩散 · 验证', 'Observe · Constrain · Diffuse · Validate'),
    'omniforge':     ('需求 · 构件 · 求解 · 交付', 'Intent · Assemble · Solve · Deliver'),
    'wiscomper':     ('表达 · 编译 · 探索 · 迭代', 'Describe · Compile · Explore · Refine'),
    'tenet':         ('假设 · 演化 · 诊断 · 复核', 'Hypothesize · Evolve · Diagnose · Verify'),
    'rainbow-skill': ('提炼 · 封装 · 复用 · 共创', 'Distill · Package · Reuse · Share'),
    'ai-engineer':   ('意图 · 几何 · 计算 · 优化', 'Intent · Geometry · Compute · Optimize'),
    'ai-revolution': ('问题 · 机制 · 实验 · 表达', 'Question · Mechanism · Experiment · Explain'),
    'science-studio':('选题 · 脚本 · 画面 · 制作', 'Question · Script · Visuals · Produce'),
    'manim':         ('抽象 · 构图 · 运动 · 复用', 'Abstract · Compose · Animate · Reuse'),
}


def source(path):
    return path if path.startswith(('http://', 'https://')) else RAW + path


def picture(dark, light, alt, width=None, height=None):
    size = (f' width="{width}"' if width else '') + (f' height="{height}"' if height else '')
    return (
        f'<picture>'
        f'<source media="(prefers-color-scheme: dark)" srcset="{source(dark)}"/>'
        f'<source media="(prefers-color-scheme: light)" srcset="{source(light)}"/>'
        f'<img src="{source(light)}"{size} alt="{escape(alt, quote=True)}"/>'
        f'</picture>'
    )


def hero_banner():
    alt = 'rainbow鱼 · 浙江大学博士在读 / PhD student at Zhejiang University'
    return (
        f'<picture>'
        f'<source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: dark)" srcset="{source(f"assets/readme/profile-banner.svg?v={VER}")}"/>'
        f'<source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: light)" srcset="{source(f"assets/readme/profile-banner-light.svg?v={VER}")}"/>'
        f'<source media="(prefers-color-scheme: dark)" srcset="{source(f"assets/readme/profile-banner-dark-flow.webp?v={VER}")}"/>'
        f'<source media="(prefers-color-scheme: light)" srcset="{source(f"assets/readme/profile-banner-light-flow.webp?v={VER}")}"/>'
        f'<img src="{source(f"assets/readme/profile-banner-light-flow.webp?v={VER}")}" width="100%" alt="{escape(alt, quote=True)}"/>'
        f'</picture>'
    )


def component(stem, alt, width=None, height=None):
    result = picture(f'assets/components/{stem}-dark.svg?v={VER}', f'assets/components/{stem}-light.svg?v={VER}', alt, width, height)
    if stem.startswith(('project-', 'skills-', 'drawer-', 'identity-')):
        narrow = ''.join(
            f'<source media="(max-width: 600px) and (prefers-color-scheme: {theme})" srcset="{source(f"assets/components/{stem}-mobile-{theme}.svg?v={VER}")}"/>'
            for theme in ('dark', 'light')
        )
        result = result.replace('<picture>', '<picture>' + narrow, 1)
    return result


def pill_action(stem, zh, en, url, lang, icon='arrow', primary=False, slug=None, height='40'):
    label = en if lang == 'en' else zh
    for theme in ('light', 'dark'):
        (OUT / f'button-{stem}-{lang}-{theme}.svg').write_text(
            pill_button(label, theme, icon=icon, primary=primary, slug=slug), encoding='utf-8'
        )
    return f'<a href="{escape(url, quote=True)}">' + component(f'button-{stem}-{lang}', label, height=height) + '</a>'


def drawer(stem, zh, en, lang):
    label = en if lang == 'en' else zh
    hint = 'Click to expand / collapse' if lang == 'en' else '点击展开 / 收起'
    for theme in ('light', 'dark'):
        bg, ink, muted, border = ('#1c272e', '#eff3ee', '#b7c6c9', '#31434b') if theme == 'dark' else ('#f5f1e6', '#193039', '#4d636b', '#ddd6c6')
        motif = {'projects': 'compass', 'tools': 'toolbox', 'activity': 'calendar', 'archive': 'archive'}[stem]
        for mobile in (False, True):
            w, h = (640, 186) if mobile else (1200, 128)
            body = f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="24" fill="{bg}" stroke="{border}" stroke-width="2"/>'
            body += painted_icon(motif, 18, 30 if mobile else 20, 72)
            label_lines = lines(label, 25 if mobile and lang == 'en' else 14 if mobile else 80)
            for i, line in enumerate(label_lines):
                body += text(108, 60 + i * 36, line, 28 if mobile else 27, ink, 650)
            body += text(108, 144 if mobile else 96, hint, 21 if mobile else 18, muted)
            body += painted_icon('expand', w - 78, h / 2 - 28, 56)
            body += brush_divider(34, h - 24, w - 68, 14)
            suffix = '-mobile' if mobile else ''
            (OUT / f'drawer-{stem}-{lang}{suffix}-{theme}.svg').write_text(svg(w, h, label + ' — ' + hint, body), encoding='utf-8')
    return '<summary>' + component(f'drawer-{stem}-{lang}', label + ' · ' + hint, '100%') + '</summary>'


def flagship_spread(p, idx, lang):
    """Alternating Z-pattern living watercolor cinema spread (01-04 all moving in HD!)."""
    en = lang == 'en'
    slug = p['slug']
    site = SITE + ('?lang=en' if en else '')
    title = p['en'] if en else p['name']
    subtitle = p['title'] if en else p['zh']
    desc = p['en_desc'] if en else p['desc']
    status = p['en_status'] if en else p['status']
    steps = WORKFLOW_STEPS[slug][1 if en else 0]
    url = site + p['url'] if p['url'].startswith('#') else p['url']
    alt = f'{title} — {"Living watercolor cinema preview" if en else "水彩动态场景展示"}'

    cinema_cell = (
        f'<td width="57%" valign="middle">'
        f'<a href="{escape(url, quote=True)}"><picture>'
        f'<source media="(prefers-reduced-motion: reduce)" srcset="{source(f"assets/components/illustrations/{slug}.webp?v={VER}")}"/>'
        f'<img src="{source(f"assets/profile/flow/{slug}-flow.webp?v={VER}")}" width="100%" alt="{escape(alt, quote=True)}"/>'
        f'</picture></a>'
        f'</td>'
    )

    badge = picture(f'assets/components/badge-{slug}-dark.svg?v={VER}', f'assets/components/badge-{slug}-light.svg?v={VER}', p['tag'], height='32')
    if slug == 'physcast':
        btns = (
            pill_action('oceanforge', '体验海洋世界 ↗', 'OceanForge ↗', 'https://oceanforge.org/', lang, icon='arrow', primary=True, slug=slug, height='36')
            + ' ' + pill_action(slug, '项目详情', 'Details', site + '#physcast', lang, icon='book', primary=False, slug=slug, height='36')
        )
    elif slug == 'tenet':
        btns = (
            pill_action('tenet', '前沿详情 ↗', 'Explore ↗', site + '#tenet', lang, icon='arrow', primary=True, slug=slug, height='36')
            + ' ' + pill_action('tenet-collab', '研究交流', 'Collaborate', '#collaborate', lang, icon='leaf', primary=False, slug=slug, height='36')
        )
    else:
        btns = pill_action(slug, '查看项目 ↗', 'Explore ↗', url, lang, icon='arrow', primary=True, slug=slug, height='36')
        if p['repo'] and not url.startswith('https://github.com/'):
            btns += ' ' + pill_action('source', '查看源码', 'Source', 'https://github.com/rainbowyuyu/' + p['repo'], lang, icon='code', primary=False, slug=slug, height='36')

    copy_cell = (
        f'<td width="43%" valign="middle">\n'
        f'<p>{badge}</p>\n'
        f'<h3>{escape(title)}</h3>\n'
        f'<p><strong>{escape(subtitle)}</strong></p>\n'
        f'<p>{escape(desc)}</p>\n'
        f'<p><sub><strong>{escape(steps)}</strong></sub><br/><sub>{escape(status)} · {escape(" / ".join(p["tags"]))}</sub></p>\n'
        f'<p>{btns}</p>\n'
        f'</td>'
    )

    cells = (cinema_cell + '\n' + copy_cell) if idx % 2 == 0 else (copy_cell + '\n' + cinema_cell)
    return f'<table>\n<tr>\n{cells}\n</tr>\n</table>'


def featured_open_spread(p, lang):
    """Wide horizontal illustrated banner for rainbow-skill inside the open-source archive."""
    en = lang == 'en'
    slug = p['slug']
    art_name = p.get('art', slug)
    title = p['en'] if en else p['name']
    subtitle = p['title'] if en else p['zh']
    desc = p['en_desc'] if en else p['desc']
    status = p['en_status'] if en else p['status']
    url = p['url']
    img_src = source(f'assets/components/illustrations/{art_name}.webp?v={VER}')
    badge = picture(f'assets/components/badge-{slug}-dark.svg?v={VER}', f'assets/components/badge-{slug}-light.svg?v={VER}', p['tag'], height='30')
    btn = pill_action(slug, '打开技能库 ↗', 'Open Skills ↗', url, lang, icon='code', primary=True, slug=slug, height='35')
    return (
        f'<table>\n<tr>\n'
        f'<td width="46%" valign="middle"><a href="{escape(url, quote=True)}"><img src="{img_src}" width="100%" alt="{escape(title, quote=True)}"/></a></td>\n'
        f'<td width="54%" valign="middle">\n'
        f'<p>{badge}</p>\n'
        f'<h4>{escape(title)}</h4>\n'
        f'<p><strong>{escape(subtitle)}</strong></p>\n'
        f'<p>{escape(desc)}</p>\n'
        f'<p><sub>{escape(status)} · {escape(" / ".join(p["tags"]))}</sub></p>\n'
        f'<p>{btn}</p>\n'
        f'</td>\n</tr>\n</table>'
    )


def gallery_card_cell(p, lang):
    en = lang == 'en'
    slug = p['slug']
    art_name = p.get('art', slug)
    site = SITE + ('?lang=en' if en else '')
    title = p['en'] if en else p['name']
    subtitle = p['title'] if en else p['zh']
    desc = p['en_desc'] if en else p['desc']
    status = p['en_status'] if en else p['status']
    url = site + p['url'] if p['url'].startswith('#') else p['url']
    img_src = source(f'assets/components/illustrations/{art_name}.webp?v={VER}')
    badge = picture(f'assets/components/badge-{slug}-dark.svg?v={VER}', f'assets/components/badge-{slug}-light.svg?v={VER}', p['tag'], height='28')
    btns = pill_action(slug, '查看项目 ↗', 'Explore ↗', url, lang, icon='arrow', primary=False, slug=slug, height='34')
    if p['repo'] and not url.startswith('https://github.com/'):
        btns += ' ' + pill_action('source', '查看源码', 'Source', 'https://github.com/rainbowyuyu/' + p['repo'], lang, icon='code', primary=False, slug=slug, height='34')

    return (
        f'<td width="50%" valign="top">\n'
        f'<p><a href="{escape(url, quote=True)}"><img src="{img_src}" width="100%" alt="{escape(title, quote=True)}"/></a></p>\n'
        f'<p>{badge}</p>\n'
        f'<h4>{escape(title)}</h4>\n'
        f'<p><strong>{escape(subtitle)}</strong></p>\n'
        f'<p>{escape(desc)}</p>\n'
        f'<p><sub>{escape(status)} · {escape(" / ".join(p["tags"]))}</sub></p>\n'
        f'<p>{btns}</p>\n'
        f'</td>'
    )


def collaboration_spread(lang):
    """Illustrated sunlit wooden drafting-table closing spread with living prism rainbow."""
    en = lang == 'en'
    tr = lambda z, e: e if en else z
    alt = tr('rainbow鱼的阳光书桌、棱镜彩虹与游鱼封蜡信笺', 'Sunlit scholar drafting table with crystal prism rainbow and fish-sealed letter')
    art_cell = (
        f'<td width="52%" valign="middle">'
        f'<a href="mailto:rainbowyu619@163.com"><picture>'
        f'<source media="(prefers-reduced-motion: reduce)" srcset="{source(f"assets/components/illustrations/atelier.webp?v={VER}")}"/>'
        f'<img src="{source(f"assets/profile/flow/atelier-flow.webp?v={VER}")}" width="100%" alt="{escape(alt, quote=True)}"/>'
        f'</picture></a>'
        f'</td>'
    )
    tracks = (
        '<p>'
        '🔹 <strong>Ocean World &amp; Diffusion Physics</strong> · Multi-physics diffusion, wind/wave/typhoon dynamics<br/>'
        '🔸 <strong>Computable Assemblies &amp; Agents</strong> · 3D assembly compilation, printability, FEM &amp; topology<br/>'
        '🔹 <strong>Computational Worlds &amp; Audits</strong> · Evolving executable thought (TENET) &amp; model diagnostics<br/>'
        '🔸 <strong>Visual Science &amp; Open Skills</strong> · Interactive 3D / Manim films &amp; <code>rainbow-skill</code>'
        '</p>'
        if en else
        '<p>'
        '🔹 <strong>海洋世界与扩散物理</strong> · 多物理场条件扩散、海浪/台风/风场与不确定性验证<br/>'
        '🔸 <strong>可计算构件与工程智能体</strong> · 三维场景编译、可打印性检验、FEM 与拓扑优化<br/>'
        '🔹 <strong>计算世界与模型机理</strong> · 演化可执行思维（TENET）与非局部控制奇点诊断<br/>'
        '🔸 <strong>科学可视化与开源技能</strong> · 交互 3D / Manim 硬核科普与 <code>rainbow-skill</code> 共建'
        '</p>'
    )
    btns = (
        pill_action('email-collab', '邮件联系 ↗', 'Email Me ↗', 'mailto:rainbowyu619@163.com', lang, 'leaf', primary=True, height='36') + ' '
        + pill_action('ocean-collab', '海洋世界 ↗', 'OceanForge ↗', 'https://oceanforge.org/', lang, 'arrow', slug='physcast', height='36') + ' '
        + pill_action('skills-collab', '开源技能 ↗', 'rainbow-skill ↗', 'https://github.com/rainbowyuyu/rainbow-skill', lang, 'code', slug='rainbow-skill', height='36')
    )
    copy_cell = (
        f'<td width="48%" valign="middle">\n'
        f'<h3>{escape(tr("连接科学与想象，一起把硬核想法做出来。", "Science meets imagination — let\'s build together."))}</h3>\n'
        f'<p>{escape(tr("如果你在海洋物理、工程构件、计算世界或硬核科学表达方向有课题与想法，欢迎随时来信或提 Issue 交流。", "Open to academic collaborations, engineering co-development and open-source exchanges across these four tracks:"))}</p>\n'
        f'{tracks}\n'
        f'<p>{btns}</p>\n'
        f'<p><sub>{tr("直达邮箱：", "Direct email: ")}<code>rainbowyu619@163.com</code> · <a href="https://rainbowyuyu.github.io/rainbowyuyu/{("?lang=en" if en else "")}">{tr("浏览动态主页 ↗", "Live portfolio ↗")}</a></sub></p>\n'
        f'</td>'
    )
    return f'<a id="collaborate"></a>\n\n{section_heading(tr("写一封信，从好奇心开始合作。", "Open an envelope — let\'s collaborate."))}\n\n<table>\n<tr>\n{art_cell}\n{copy_cell}\n</tr>\n</table>'


def metric(stem, alt, width):
    return picture(f'github-metrics/{stem}-dark.svg?v=icons-v8', f'github-metrics/{stem}-light.svg?v=icons-v8', alt, width)


def landscape():
    prefix = 'profile-3d-contrib/profile-rainbow-'
    reduced = ''.join(
        f'<source media="(prefers-reduced-motion: reduce) and (prefers-color-scheme: {theme})" srcset="{source(prefix+theme+"-static.svg?v=studio-v6")}"/>'
        for theme in ('dark', 'light')
    )
    return picture(prefix + 'dark.svg?v=studio-v6', prefix + 'light.svg?v=studio-v6', 'Rainbow contribution landscape', '100%').replace('<picture>', '<picture>' + reduced, 1)


def section_heading(label):
    return '<p align="center"><img src="' + RAW + f'assets/components/icons/divider-fish.png?v={VER}" width="88%" alt=""/></p><h3>' + escape(label) + '</h3>'


def main():
    write_static_banners()
    generate()
    for lang in ('zh', 'en'):
        en = lang == 'en'
        site = SITE + ('?lang=en' if en else '')
        tr = lambda z, e: e if en else z

        nav_bar = (
            '<p align="center">'
            + pill_action('portfolio', '动态主页 ↗', 'Portfolio ↗', site, lang, 'leaf', primary=True, height='37') + ' '
            + pill_action('ocean-nav', '海洋世界 ↗', 'OceanForge ↗', 'https://oceanforge.org/', lang, 'arrow', slug='physcast', height='37') + ' '
            + pill_action('wiscomper-nav', '智算视界 ↗', 'Wiscomper ↗', 'https://www.wiscomper.com/', lang, 'book', slug='wiscomper', height='37') + ' '
            + pill_action('films', '科学影像 ↗', 'Films ↗', 'https://space.bilibili.com/343585138', lang, 'play', height='37') + ' '
            + pill_action('collab-nav', '与我合作', 'Collaborate', '#collaborate', lang, 'status', height='37')
            + '</p>'
        )

        # Open-source archive inside drawer: featured rainbow-skill banner + 2x2 grid
        featured_skill = PROJECTS[4]
        grid_projects = PROJECTS[5:]
        grid_rows = []
        for i in range(0, len(grid_projects), 2):
            pair = grid_projects[i:i+2]
            grid_rows.append('<tr>\n' + '\n'.join(gallery_card_cell(p, lang) for p in pair) + '\n</tr>')
        more_grid = featured_open_spread(featured_skill, lang) + '\n\n<table>\n' + '\n'.join(grid_rows) + '\n</table>'

        blocks = [
            '<!-- Generated by scripts/generate_readme.py from assets/catalog/projects.json. -->',
            '<p align="right">' + ('<a href="README.md">简体中文</a> / <strong>English</strong>' if en else '<strong>简体中文</strong> / <a href="README.en.md">English</a>') + '</p>',
            '<a href="' + site + '">' + hero_banner() + '</a>',
            nav_bar,
            '<p>' + component(f'identity-pillars-{lang}', 'Ocean World · Computable Assemblies · Visual Worlds · TENET', '100%') + '</p>',
            '<a id="projects"></a>',
            section_heading(tr('四座相连的世界，正在实时运转。', 'Four connected worlds, alive in motion.')),
            tr('从海洋世界模型与通用扩散物理、可计算构件与工程智能体、三维智算视界，到演化计算世界与模型机理——四组首尾无缝的实时水彩动态画幅。', 'Ocean world models & diffusion physics, computable engineering assemblies, 3D visual compilation, and evolving computational worlds — four seamless living watercolor loops.'),
        ]

        # 4 Flagship Living Flow Spreads (01-04) ALWAYS visible and moving directly on GitHub!
        for idx, p in enumerate(PROJECTS[:4]):
            blocks.append(flagship_spread(p, idx, lang))

        # 5 Open-source works (rainbow-skill + 4 repos) inside one clean illustrated drawer
        blocks += [
            '<details>',
            drawer('projects', '还有 5 个开源技能库与研究创作项目', 'Five more open-source skills & projects', lang),
            '',
            more_grid,
            '',
            '</details>',
            '<sub>' + tr('研究与开发持续进行，功能与验证范围以各项目文档为准。', 'Research and development remain ongoing; see each project’s documentation for functionality and validation scope.') + '</sub>',
            '<a id="toolbox"></a>',
            section_heading(tr('把想法做出来的工具。', 'Tools for making ideas real.')),
        ]

        for skill in SKILLS:
            blocks.append('<p>' + component('skills-' + skill['id'] + '-' + lang, (skill['en'] if en else skill['zh']) + ' · ' + ', '.join(skill['tools']), '100%') + '</p>')
        more = dict(id='extra', zh='更多工具', en='More tools', desc='工具因问题而选，作品随好奇心展开。', en_desc='Different tools for different questions.', tools=['C', 'C++', 'Java', 'GitHub', 'Markdown', 'Audition'])
        for theme in ('light', 'dark'):
            for mobile in (False, True):
                suffix = '-mobile' if mobile else ''
                (OUT / f'skills-extra-{lang}{suffix}-{theme}.svg').write_text(skill_card(more, lang, theme, mobile), encoding='utf-8')

        blocks += [
            '<details>',
            drawer('tools', '更多工具与熟悉的伙伴', 'More tools & familiar companions', lang),
            '<p>' + component('skills-extra-' + lang, ', '.join(more['tools']), '100%') + '</p>',
            '</details>',
            '<a id="activity"></a>',
            section_heading(tr('日复一日，留下痕迹。', 'Small steps, day by day.')),
            '<p>' + metric('base', 'GitHub public activity', '400') + ' ' + metric('languages.indepth', 'Public source languages', '400') + '</p>',
            '<p>' + metric('habits.charts', 'Activity rhythm', '400') + ' ' + metric('wakatime', 'WakaTime recorded activity', '400') + '</p>',
            '<p align="center">' + metric('streak', 'Contribution streak', '90%') + '</p>',
            landscape(),
            '<details>',
            drawer('activity', '贡献动画与更多记录', 'Contribution motion & more records', lang),
            '<picture><source media="(prefers-color-scheme: dark)" srcset="' + source('profile-snake-contrib/github-contribution-grid-snake-dark.svg') + '"/><img src="' + source('profile-snake-contrib/github-contribution-grid-snake.svg') + '" width="100%" alt="Animated contribution snake"/></picture>',
            '<p>' + metric('calendar.full', 'Contribution calendar', '100%') + '</p>',
            '<p>' + metric('activity', 'Recent public activity', '100%') + '</p>',
            '</details>',
            '<sub>' + tr('每日任务更新卡片。WakaTime 为最近 7 天真实记录；来源不可用时保留上次快照，请以卡片时间和更新状态判断时效。', 'Daily jobs refresh stored cards. WakaTime shows measured activity over seven days. Unavailable sources retain their last snapshot; check timestamps and update status for freshness.') + '</sub>',
            '<details>',
            drawer('archive', '历史卡片与更新记录', 'Card archive & update records', lang),
            '<p>'
            + pill_action('archive', '历史卡片', 'Card archive', 'github-metrics/', lang, 'archive', height='38') + ' '
            + pill_action('status', '更新状态', 'Update status', 'assets/profile/activity-status.json', lang, 'status', height='38') + ' '
            + pill_action('actions', '自动更新', 'Automation', 'https://github.com/rainbowyuyu/rainbowyuyu/actions', lang, 'code', height='38')
            + '</p>',
            '<p><sub>' + tr('目录中的旧版卡片为历史快照，不代表当前统计。', 'Older cards in the directory are archived snapshots, not current statistics.') + '</sub></p>',
            '</details>',
            collaboration_spread(lang),
            '<p align="center"><sub>' + tr('保持好奇，持续创造。', 'Stay curious. Keep creating.') + ' · <a href="assets/readme/ATTRIBUTION.md">' + tr('素材与致谢', 'Artwork & credits') + '</a></sub></p>',
        ]
        (ROOT / ('README.en.md' if en else 'README.md')).write_text('\n\n'.join(blocks).rstrip() + '\n', encoding='utf-8', newline='\n')
    print('Generated v6 living-gallery bilingual profiles with 4 Flow spreads + illustrated Atelier closing.')


if __name__ == '__main__':
    main()
