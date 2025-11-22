"""analyze_reception_no_api.py
Combine outputs from youtube_scraper_no_api.py & twitter_scraper_no_api.py
Generate integrated sentiment + theme summary and a markdown report.
"""
from __future__ import annotations
import json, csv, argparse, statistics as stats
from pathlib import Path
from typing import List, Dict


def load_jsonl(path: Path) -> List[Dict]:
    data = []
    with path.open('r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                data.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return data


def aggregate(records: List[Dict], label: str):
    sentiments = {}
    themes = {}
    for r in records:
        s = r.get('sentiment')
        if s:
            sentiments[s] = sentiments.get(s,0)+1
        for t in (r.get('themes','') or '').split(','):
            if t:
                themes[t] = themes.get(t,0)+1
    total = len(records) or 1
    return {
        'label': label,
        'total': len(records),
        'sentiments': {k: (v, v/total*100) for k,v in sentiments.items()},
        'themes': {k: (v, v/total*100) for k,v in themes.items()}
    }


def write_markdown(out_path: Path, aggregates: List[Dict]):
    with out_path.open('w', encoding='utf-8') as md:
        md.write('# Reception Analysis (No Official APIs)\n\n')
        for ag in aggregates:
            md.write(f"## {ag['label']}\n")
            md.write(f"Total items: **{ag['total']}**\n\n")
            md.write('### Sentiment\n')
            for k,(c,p) in ag['sentiments'].items():
                md.write(f"- {k}: {c} ({p:.1f}%)\n")
            md.write('\n### Themes\n')
            for k,(c,p) in ag['themes'].items():
                md.write(f"- {k}: {c} ({p:.2f}%)\n")
            md.write('\n---\n')
        md.write('\n_Report generated for educational analysis._\n')
    print(f"Markdown report written -> {out_path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--youtube', help='Path to YouTube .jsonl output', required=True)
    ap.add_argument('--twitter', help='Path to Twitter .jsonl output', required=False)
    ap.add_argument('--output', default='reception_report_no_api.md')
    args = ap.parse_args()

    aggregates = []
    yt_path = Path(args.youtube)
    if yt_path.exists():
        yt_data = load_jsonl(yt_path)
        aggregates.append(aggregate(yt_data, 'YouTube Comments'))
    if args.twitter:
        tw_path = Path(args.twitter)
        if tw_path.exists():
            tw_data = load_jsonl(tw_path)
            aggregates.append(aggregate(tw_data, 'Tweets'))
    if not aggregates:
        print('No data sources loaded.')
        return
    write_markdown(Path(args.output), aggregates)

if __name__ == '__main__':
    main()
