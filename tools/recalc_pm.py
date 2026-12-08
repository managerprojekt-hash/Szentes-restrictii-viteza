"""Recalculează timpii pierduți (pm, pmR, pmM) în data/dec/*.json.gz și statisticile din data/index.json,
din câmpurile deja stocate (ct, L, v, vx), fără a reciti buletinele."""
import os, sys, json, gzip, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timp import toate
import build
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
idx_p = os.path.join(ROOT, 'data', 'index.json'); idx = json.load(open(idx_p))
for jp in sorted(glob.glob(os.path.join(ROOT, 'data', 'dec', '*.json.gz'))):
    d = json.load(gzip.open(jp, 'rt', encoding='utf-8'))
    for r in d['res']: r.update(toate(r['ct'], r['L'], r['v'], r.get('vx')))
    with gzip.open(jp, 'wt', encoding='utf-8', compresslevel=9) as fz: json.dump(d, fz, ensure_ascii=False, separators=(',', ':'))
    if d['id'] in idx['decade']: idx['decade'][d['id']]['stats'] = build.stats(d['res'])
json.dump(idx, open(idx_p, 'w'), ensure_ascii=False, separators=(',', ':'))
