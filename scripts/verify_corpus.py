#!/usr/bin/env python3
"""Verify Auroboryai corpus layout and self-hosted CI guard without modifying papers or claims."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WF_DIR = os.path.join(ROOT, ".github", "workflows")
HOSTED_RE = re.compile(r"runs-on:\s*(ubuntu-|macos-|windows-)", re.I)
def main() -> int:
    errors = []
    for req in ('README.md', 'claims.md', 'build.sh', '.typst-content-manifest.json'):
        if not os.path.isfile(os.path.join(ROOT, req)):
            errors.append(f'Missing required file: {req}')
    try:
        json.load(open(os.path.join(ROOT, '.typst-content-manifest.json'), encoding='utf-8'))
    except Exception as exc:
        errors.append(f'Invalid .typst-content-manifest.json: {exc}')
    papers_dir = os.path.join(ROOT, 'papers')
    paper_dirs = sorted(d for d in os.listdir(papers_dir) if os.path.isdir(os.path.join(papers_dir, d))) if os.path.isdir(papers_dir) else []
    if not paper_dirs:
        errors.append('No paper directories found under papers/')
    if os.path.isdir(WF_DIR):
        for fn in sorted(os.listdir(WF_DIR)):
            fp = os.path.join(WF_DIR, fn)
            if os.path.isfile(fp) and HOSTED_RE.search(open(fp, encoding='utf-8').read()):
                errors.append(f'Hosted runner label in .github/workflows/{fn}')
    if errors:
        for e in errors: print('FAIL:', e, file=sys.stderr)
        return 1
    print(f'OK: Auroboryai corpus verified ({len(paper_dirs)} paper dirs, manifest valid JSON, self-hosted CI clean)')
    return 0
if __name__ == '__main__': raise SystemExit(main())
