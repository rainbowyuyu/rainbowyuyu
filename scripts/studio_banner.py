"""Illustrated identity and disclosure artwork for the GitHub profile (reduced-motion static SVG)."""
from html import escape
from pathlib import Path
from studio_art import illustration, image_uri, star, MOTION
from handpainted_icons import brush_divider

FONT = 'Segoe UI,PingFang SC,Microsoft YaHei,Arial,sans-serif'
SERIF = 'Noto Serif SC,Songti SC,Georgia,serif'
ROOT = Path(__file__).resolve().parents[1]


def banner(theme):
    dark = theme == 'dark'
    ink = '#f1f4ef' if dark else '#193039'
    muted = '#b0c3ca' if dark else '#4c626a'
    accent = '#94dac2' if dark else '#1f7266'
    pill_bg = 'rgba(36,49,57,0.88)' if dark else 'rgba(239,234,221,0.90)'
    pill_stroke = 'rgba(148,218,194,0.34)' if dark else 'rgba(31,114,102,0.24)'
    frame_stroke = 'rgba(232,240,236,0.15)' if dark else 'rgba(25,48,57,0.11)'
    stars = ''.join(star(x, y, c, s, d) for x, y, c, s, d in [
        (736, 178, '#dfb676', 8, 0), (1320, 82, '#e2b7a9', 8, -1),
        (1370, 360, '#9bd0bf', 6, -2), (835, 392, '#c8b4db', 5, -.5)])
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="810" viewBox="0 0 1440 810" role="img" aria-labelledby="title desc">
<title id="title">rainbow鱼 · 浙江大学博士在读</title><desc id="desc">PhD student at Zhejiang University. Physical AI, engineering agents and scientific visualization.</desc>
<defs><clipPath id="paper"><rect width="1440" height="810" rx="30"/></clipPath></defs><style>{MOTION}</style>
<g clip-path="url(#paper)"><image width="1440" height="810" href="{image_uri('hero-'+theme+'.jpg')}"/>
{stars}
{illustration('logo-'+theme+'.png',58,52,50,58)}
<rect x="128" y="62" width="298" height="38" rx="19" fill="{pill_bg}" stroke="{pill_stroke}" stroke-width="1.2"/>
<circle cx="148" cy="81" r="4.5" fill="{accent}"/>
<g font-family="{FONT}">
<text x="164" y="86" fill="{muted}" font-size="16" font-weight="600" letter-spacing="1.5">RESEARCH · BUILD · CREATE</text>
<text x="54" y="276" fill="{ink}" font-size="102" letter-spacing="-4" font-weight="700">rainbow鱼<tspan fill="{accent}">.</tspan></text>
{brush_divider(52, 314, 460, 22)}
<text x="58" y="408" fill="{ink}" font-family="{SERIF}" font-size="42" font-weight="700">浙江大学博士在读</text>
<text x="60" y="454" fill="{muted}" font-size="23" font-weight="500">PhD student at Zhejiang University</text>
<text x="58" y="544" fill="{ink}" font-family="{SERIF}" font-size="31" font-weight="600">让 AI 理解物理，让知识看得见。</text>
<text x="60" y="586" fill="{muted}" font-size="20">Physical AI · Engineering Agents · Visual Stories</text>
<line x1="58" y1="678" x2="404" y2="678" stroke="{pill_stroke}" stroke-width="1.2"/>
<text x="58" y="716" fill="{accent}" font-size="19" font-weight="500">保持好奇，持续创造 · Stay curious.</text>
</g></g><rect x="1" y="1" width="1438" height="808" rx="30" fill="none" stroke="{frame_stroke}" stroke-width="2"/></svg>'''


def write_static_banners():
    out = ROOT / 'assets/readme'
    (out / 'profile-banner-light.svg').write_text(banner('light'), encoding='utf-8')
    (out / 'profile-banner.svg').write_text(banner('dark'), encoding='utf-8')


def disclosure_banner(name, lang, theme):
    dark = theme == 'dark'
    ink = '#eef2ee' if dark else '#193039'
    bg = '#202a30' if dark else '#f8f4ea'
    muted = '#bdc9ca' if dark else '#526b70'
    accent = '#abdccb' if dark else '#1f7266'
    button = '#31443f' if dark else '#e1eee5'
    if lang == 'en':
        title = 'Four more projects' if name == 'projects' else 'Activity & archive'
        hint, action = 'Click to unfold this collection', 'Open / Close'
    else:
        title = '还有 4 个作品，等你发现' if name == 'projects' else '翻开每日活动与历史卡片'
        hint, action = '点击这里，展开这份作品集' if name == 'projects' else '点击这里，查看完整记录', '展开 / 收起'
    icon = 'robot' if name == 'projects' else 'brushes'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="104" viewBox="0 0 720 104" role="img" aria-label="{escape(title)}">
<style>{MOTION}</style><rect x=".5" y=".5" width="719" height="103" rx="22" fill="{bg}"/>
{illustration(icon+'.png',14,11,80,78,True)}
<g font-family="{FONT}"><text x="112" y="43" font-size="23" font-weight="600" fill="{ink}">{escape(title)}</text>
<text x="113" y="73" font-size="15" fill="{muted}">{hint}</text>
<rect x="553" y="30" width="145" height="43" rx="22" fill="{button}"/>
<text x="571" y="57" font-size="15" fill="{accent}" font-weight="600">{action}</text>
<path d="m675 43 4-4 4 4m-8 12 4 4 4-4" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round"/>
</g></svg>'''
