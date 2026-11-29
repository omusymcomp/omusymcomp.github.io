"""Build a temporary site copy; generate English notices for Japanese-only pages.
Never commit generated fallback pages. Run from any working directory.
"""
import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile
import yaml

ROOT = Path(__file__).resolve().parents[1]

def add_fallbacks(content):
    for src in sorted(content.rglob('*.md')):
        if src.name.endswith('.en.md'):
            continue
        stem = src.name[:-3]
        if stem.endswith('.ja'):
            stem = stem[:-3]
        elif '.' in stem:
            continue
        dst = src.with_name(stem + '.en.md')
        if dst.exists():
            continue
        raw = src.read_text(encoding='utf-8').split('---', 2)
        if len(raw) != 3 or raw[0].strip():
            raise ValueError(f'YAML front matter required: {src}')
        meta = yaml.safe_load(raw[1]) or {}
        if meta.get('draft'):
            continue
        # Fixed slugs and translation keys are retained. Arbitrary URL overrides
        # need an explicit English counterpart to avoid URL collisions.
        if meta.get('url'):
            raise ValueError(f'Create explicit English fallback for custom url: {src}')
        keep = ('title','date','publishDate','expiryDate','slug','translationKey','project_id','areas','status','categories','tags','weight')
        stub = {k:meta[k] for k in keep if k in meta}
        stub.update(translation_fallback=True, draft=False)
        dst.write_text('---\n'+yaml.safe_dump(stub,allow_unicode=True,sort_keys=False)+'---\n',encoding='utf-8')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serve',action='store_true',help='Preview a snapshot; restart after edits')
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='lab-hugo-') as d:
        work=Path(d)/'site'
        shutil.copytree(ROOT,work,ignore=shutil.ignore_patterns('.git','public','resources','.hugo_build.lock','.venv','__pycache__'))
        add_fallbacks(work/'content')
        if args.serve:
            subprocess.run(['hugo','server','--bind','127.0.0.1','--disableFastRender'],cwd=work,check=True)
        else:
            # Prevent stale pages (including removed translations) from surviving.
            dest=ROOT/'public'
            output=work/'public'
            subprocess.run(['hugo','build','--gc','--minify','--panicOnWarning','--destination',str(output)],cwd=work,check=True)
            if dest.is_symlink():
                raise ValueError('public must not be a symlink')
            if dest.exists():
                shutil.rmtree(dest)
            shutil.copytree(output,dest)

if __name__=='__main__':
    main()
