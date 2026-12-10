"""Model-free checks; no backend startup, no provider calls and no project data writes."""
import ast
import re
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree

from PIL import Image
from backend.app.cv.pdf_render import render_document
from backend.app.llm.verify import numbers
from backend.app.rag.quality import garble_ratio

ROOT = Path(__file__).resolve().parents[2]


def test_python_syntax():
    files = list((ROOT / 'backend').rglob('*.py')) + list((ROOT / 'eval').rglob('*.py'))
    for path in files:
        ast.parse(path.read_text(encoding='utf-8-sig'), filename=str(path))
    print(f'{len(files)} Python files parsed')


def test_sample_render():
    with tempfile.TemporaryDirectory() as d:
        for ext in ('pdf', 'png'):
            source = ROOT / 'backend/tests/samples' / f'notice_en_hi.{ext}'
            pages = render_document(source, Path(d) / ext, max_side=1200)
            assert len(pages) == 1
            assert max(pages[0].width, pages[0].height) <= 1200
            with Image.open(pages[0].path) as image:
                assert image.size == (pages[0].width, pages[0].height)
                image.verify()
            print(f'{ext}: {pages[0].width}x{pages[0].height}')
        try:
            render_document(Path(d) / 'invalid.txt', Path(d) / 'bad')
        except ValueError:
            pass
        else:
            raise AssertionError('Unknown extension accepted')


def test_quality_primitives():
    assert numbers('₹1,200 [1] and ५००') == ['1200', '500']
    assert garble_ratio('The exam fee is 1200 rupees') == 0


def test_frontend_references_and_js():
    frontend = ROOT / 'frontend'
    count = 0
    for page in frontend.glob('*.html'):
        text = page.read_text(encoding='utf-8')
        for ref in re.findall(r'(?:href|src)="([^"#]+)"', text):
            url = urlsplit(ref)
            if url.scheme or url.netloc or not url.path:
                continue
            if url.path == '/':
                target = frontend / 'index.html'
            else:
                target = frontend / unquote(url.path.lstrip('/'))
            assert target.is_file(), (page.name, ref)
            count += 1
    for path in (frontend / 'js').glob('*.js'):
        source = path.read_text(encoding='utf-8')
        subprocess.run(['node', '--input-type=module', '--check'], input=source, text=True, check=True)
        for ref in re.findall(r'from\s+[\'\"](\.[^\'\"]+)[\'\"]', source):
            assert (path.parent / ref).is_file(), (path.name, ref)
    print(f'{count} local frontend references; JS syntax checked')


def test_portfolio_assets_and_links():
    for path in (ROOT / 'docs/assets').glob('*.svg'):
        ElementTree.parse(path)
    with Image.open(ROOT / 'docs/assets/pipeline-walkthrough.gif') as gif:
        assert gif.n_frames == 6
        for n in range(gif.n_frames):
            gif.seek(n)
            gif.load()
    count = 0
    for md in [ROOT / 'README.md', *(ROOT / 'docs').glob('*.md')]:
        text = md.read_text(encoding='utf-8')
        refs = re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', text)
        for a, b in refs:
            url = urlsplit(a or b)
            if url.scheme or url.netloc or not url.path:
                continue
            assert (md.parent / unquote(url.path)).exists(), (md.name, a or b)
            count += 1
    print(f'{count} local portfolio links; SVG and GIF decoded')
