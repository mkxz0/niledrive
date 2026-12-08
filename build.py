#!/usr/bin/env python3
"""Build the NileDrive real-estate listings website."""
from pathlib import Path
import json, shutil
ROOT=Path(__file__).parent
DIST=ROOT/'dist'
PAGES=[]
AR=[]
def page(slug,title,desc,lang):
    rtl=lang=='ar'
    root='../../' if rtl else '../'
    direction=' dir="rtl"' if rtl else ''
    pair_index=AR.index((slug,title,desc)) if rtl else PAGES.index((slug,title,desc))
    alt_slug=PAGES[pair_index][0] if rtl else AR[pair_index][0]
    return f'''<!doctype html><html lang="{lang}"{direction}><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{desc}"><meta name="robots" content="index,follow"><link rel="stylesheet" href="{root}assets/css/style.css"><link rel="canonical" href="https://mkxz0.github.io/niledrive/{'ar/' if rtl else ''}{slug}/"><link rel="alternate" hreflang="en" href="https://mkxz0.github.io/niledrive/{alt_slug if rtl else slug}/"><link rel="alternate" hreflang="ar" href="https://mkxz0.github.io/niledrive/ar/{slug if rtl else alt_slug}/"><link rel="alternate" hreflang="x-default" href="https://mkxz0.github.io/niledrive/{slug}/"><meta property="og:type" content="website"><meta property="og:title" content="{title} | NileDrive"><meta property="og:description" content="{desc}"><meta name="twitter:card" content="summary_large_image"><title>{title} | NileDrive Private Chauffeur Egypt</title></head><body><div id="app"></div><script>window.NILE_LANG="{lang}";window.NILE_ASSET="{root}assets/";</script><script src="{root}assets/js/app.js" defer></script></body></html>'''
def main():
    if DIST.exists(): shutil.rmtree(DIST)
    shutil.copytree(ROOT/'assets',DIST/'assets')
    shutil.copy2(ROOT/'robots.txt',DIST/'robots.txt')
    shutil.copy2(ROOT/'404.html',DIST/'404.html')
    shutil.copy2(ROOT/'index.html',DIST/'index.html')
    shutil.copy2(ROOT/'properties.html',DIST/'properties.html')
    shutil.copy2(ROOT/'admin.html',DIST/'admin.html')
    (DIST/'ar').mkdir()
    shutil.copy2(ROOT/'ar/index.html',DIST/'ar/index.html')
    shutil.copy2(ROOT/'ar/properties.html',DIST/'ar/properties.html')
    shutil.copy2(ROOT/'ar/admin.html',DIST/'ar/admin.html')
    for legal in ('privacy.html','terms.html'):
        shutil.copy2(ROOT/legal,DIST/legal)
        shutil.copy2(ROOT/'ar'/legal,DIST/'ar'/legal)
    urls=['https://mkxz0.github.io/niledrive/','https://mkxz0.github.io/niledrive/ar/']
    for slug,title,desc in PAGES:
        (DIST/slug).mkdir()
        (DIST/slug/'index.html').write_text(page(slug,title,desc,'en'),encoding='utf-8')
        urls.append(f'https://mkxz0.github.io/niledrive/{slug}/')
    for slug,title,desc in AR:
        (DIST/'ar'/slug).mkdir()
        (DIST/'ar'/slug/'index.html').write_text(page(slug,title,desc,'ar'),encoding='utf-8')
        urls.append(f'https://mkxz0.github.io/niledrive/ar/{slug}/')
    sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>'
    (DIST/'sitemap.xml').write_text(sitemap,encoding='utf-8')
    print(f'Built {len(urls)} pages into {DIST}')
if __name__=='__main__': main()
