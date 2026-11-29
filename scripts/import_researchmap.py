"""Convert disclosed researchmap achievement JSONL to publication data.
Raw exports stay outside the public repo. Output is JSON (a YAML 1.2 subset).
Unknown dates are reported and not guessed; original achievement IDs are retained.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

FIELDS = {
    'published_papers': ('paper_title', 'authors', 'publication_name'),
    'misc': ('paper_title', 'authors', 'publication_name'),
    'books_etc': ('book_title', 'authors', 'publisher'),
    'presentations': ('presentation_title', 'presenters', 'event'),
}
JP = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
INTERNATIONAL = re.compile(r'\binternational\b|\bworld (?:congress|conference|automation congress)\b|\bNAFIPS\b|congress on evolutionary computation|国際(?:会議|学会|シンポジウム)', re.I)
DOMESTIC = re.compile(r'研究会|研究発表|講演論文集|講演会|全国大会|学術講演|学術集会|年次大会|シンポジウム|ワークショップ|研究大会|大会予稿|大会論文|大会プログラム|部門大会|情報科学技術フォーラム')
PAPER_TYPES = {
    'scientific_journal': 'journal',
    'international_conference_proceedings': 'international-conference',
    'domestic_conference_proceedings': 'domestic-conference',
    'in_book': 'book',
}

def choose(value, lang):
    if not isinstance(value, dict):
        return value or ''
    return value.get(lang) or value.get('ja') or value.get('en') or ''

def lang_of(m, title):
    langs = m.get('languages') or []
    if 'jpn' in langs:
        return 'ja'
    if 'eng' in langs:
        return 'en'
    if langs:
        return 'other'
    return 'ja' if JP.search(str(choose(title, 'ja'))) else 'en' if choose(title, 'en') else 'other'

def convert(records):
    items, skipped = [], Counter()
    ids, owners = set(), set()
    for row in records:
        ins, m = row['insert'], row['merge']
        owners.add(ins.get('user_id'))
        source = ins['type']
        if source not in FIELDS:
            skipped['not_bibliography'] += 1
            continue
        if m.get('display') != 'disclosed':
            skipped['not_disclosed'] += 1
            continue
        year = re.match(r'^([0-9]{4})(?:-|$)', m.get('publication_date') or '')
        if not year or not 1800 <= int(year[1]) <= 2100:
            skipped['missing_or_invalid_year'] += 1
            print(f"Skipped invalid/missing year: {source}:{ins['id']}", file=sys.stderr)
            continue
        key, author_key, venue_key = FIELDS[source]
        lang = lang_of(m, m.get(key))
        title = choose(m.get(key), lang)
        if not isinstance(title, str) or not title.strip():
            skipped['missing_title'] += 1
            continue
        rid = f"rm-{source}-{ins['id']}"
        if not re.fullmatch(r'[A-Za-z0-9_-]+', rid) or rid in ids:
            raise ValueError(f'Invalid or duplicate ID: {rid}')
        ids.add(rid)
        venue_obj = m.get(venue_key) or {}
        venue = choose(venue_obj, lang)
        author_list = choose(m.get(author_key), lang) or []
        authors = [a['name'] for a in author_list if isinstance(a, dict) and isinstance(a.get('name'), str) and a['name'].strip()]
        if source == 'published_papers':
            kind = PAPER_TYPES.get(m.get('published_paper_type'), 'other')
        elif source == 'books_etc':
            kind = 'book'
        else:
            v = ' '.join(str(venue_obj.get(k, '')) for k in ('ja', 'en')) if isinstance(venue_obj, dict) else str(venue_obj)
            kind = 'international-conference' if INTERNATIONAL.search(v) else 'domestic-conference' if DOMESTIC.search(v) else 'misc' if source == 'misc' else 'presentation'
        item = dict(id=rid, title=title, authors=authors, year=int(year[1]), type=kind, language=lang, source_type=source)
        if m.get('published_paper_type'):
            item['source_subtype'] = m['published_paper_type']
        if venue:
            item['venue'] = venue
        for field in ('volume', 'number', 'starting_page', 'ending_page'):
            if isinstance(m.get(field), str) and m[field]:
                item[field] = m[field]
        doi = (m.get('identifiers') or {}).get('doi') or []
        doi = next((d.strip() for d in doi if isinstance(d, str) and re.fullmatch(r'10\.\d{4,9}/\S+', d.strip(), re.I)), None)
        if doi:
            item['links'] = {'doi': doi}
        items.append(item)
    if len(owners) != 1 or None in owners:
        raise ValueError('Expected one researchmap owner per export')
    items.sort(key=lambda a: (-a['year'], a['id']))
    return items, skipped

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--allow-incomplete', action='store_true', help='Allow missing-year/title records to be omitted after review')
    args = p.parse_args()
    rows = [json.loads(line) for line in args.source.read_text(encoding='utf-8-sig').splitlines() if line.strip()]
    items, skipped = convert(rows)
    print(f'Input: {len(rows)}; output: {len(items)}; skipped: {dict(skipped)}; types: {dict(Counter(x["type"] for x in items))}')
    if not args.allow_incomplete and (skipped['missing_or_invalid_year'] or skipped['missing_title']):
        p.error('Incomplete records found; review before passing --allow-incomplete')
    args.output.write_text(json.dumps({'items': items}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

if __name__ == '__main__':
    main()
