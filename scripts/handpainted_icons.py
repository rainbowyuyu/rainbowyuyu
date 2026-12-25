"""Shared watercolor icon and brush components (Retina-sized PNG8+Alpha for 10x-35x smaller SVGs)."""
from pathlib import Path
import base64
import io
from functools import lru_cache
try:
    from PIL import Image
except ImportError:
    Image = None

ROOT = Path(__file__).resolve().parents[1]
ICONS = ROOT / 'assets/components/icons'
TOOL_ICONS = {
    'Python': 'python', 'PyTorch': 'pytorch', 'MATLAB': 'matlab', 'OpenFAST / FAST.Farm': 'openfast', 'LaTeX': 'latex',
    'C': 'c', 'C++': 'cpp', 'TypeScript': 'typescript', 'Three.js': 'threejs', 'Docker': 'docker', 'Git': 'git', 'MySQL': 'mysql',
    'Manim': 'manim', 'Blender': 'blender', 'Photoshop': 'photoshop', 'Premiere': 'premiere', 'After Effects': 'after-effects',
    'Audition': 'audition', 'Java': 'java', 'GitHub': 'github', 'Markdown': 'markdown',
    'Adaptive Agents': 'toolbox', 'FEM': 'threejs', 'Topology Optimization': 'compass', 'Multimodal AI': 'compass', 'Canvas 2D': 'notebook',
    'Geometry': 'threejs', 'Optimization': 'compass', 'AI Education': 'notebook', 'Visual Narratives': 'film',
    'Experiments': 'toolbox', 'Science Communication': 'notebook', 'Video Tools': 'film', 'Motion': 'activity', 'Creative Coding': 'manim',
}


@lru_cache(maxsize=256)
def data_uri(name, max_w=None, max_h=None):
    src = ICONS / (name + '.png')
    if max_w is None or Image is None:
        return 'data:image/png;base64,' + base64.b64encode(src.read_bytes()).decode('ascii')
    im = Image.open(src).convert('RGBA')
    target_w = min(im.width, int(max_w))
    target_h = min(im.height, int(max_h)) if max_h else max(1, int(round(im.height * (target_w / im.width))))
    if (target_w, target_h) != im.size:
        im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
    colors = 128 if target_w <= 96 else 192
    q = im.quantize(colors=colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
    buf = io.BytesIO()
    q.save(buf, format='PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')


def painted_icon(name, x, y, size):
    # 2x Retina quantized PNG8+Alpha: 28px button icon -> 64px (~2 KB vs 75 KB!)
    px = 64 if size <= 36 else 128 if size <= 80 else 192
    return f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="{data_uri(name, px, px)}"/>'


def brush_divider(x, y, width, height=40, fish=False):
    name = 'divider-fish' if fish else 'divider-brush'
    tw = 520 if fish else 480
    th = 44 if fish else 32
    return f'<image x="{x}" y="{y}" width="{width}" height="{height}" preserveAspectRatio="none" href="{data_uri(name, tw, th)}"/>'
