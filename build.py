#!/usr/bin/env python3
"""Generate 60 SEO-ready static landing pages (30 English + 30 Arabic)."""
from pathlib import Path
import json, shutil
ROOT=Path(__file__).parent
DIST=ROOT/'dist'
PAGES=[
('airport-transfers','Airport Transfers','Reliable private airport pickups and drop-offs across Egypt.'),
('cairo-airport-transfer','Cairo Airport Transfer','Private chauffeur pickup from Cairo International Airport.'),
('alexandria-transfers','Alexandria Transfers','Comfortable private rides to and from Alexandria.'),
('giza-private-driver','Giza Private Driver','Explore Giza with a professional private driver.'),
('cairo-city-tours','Cairo City Tours','Discover Cairo on a flexible private chauffeur tour.'),
('intercity-transfers','Intercity Transfers','Travel between Egyptian cities in comfort.'),
('north-coast-transfers','North Coast Transfers','Private transfers to Egypt’s North Coast.'),
('ain-sokhna-transfers','Ain Sokhna Transfers','Door-to-door rides to Ain Sokhna resorts.'),
('hurghada-transfers','Hurghada Transfers','Private transfers for Hurghada hotels and airport.'),
('sharm-el-sheikh-transfers','Sharm El Sheikh Transfers','Private chauffeur services in Sharm El Sheikh.'),
('luxor-transfers','Luxor Transfers','Private transport for Luxor visits and transfers.'),
('aswan-transfers','Aswan Transfers','Comfortable private rides around Aswan.'),
('business-chauffeur','Business Chauffeur','Professional executive transport for business travel.'),
('family-transfers','Family Transfers','Spacious vehicles for family journeys.'),
('luxury-suv','Luxury SUV Chauffeur','Premium SUV rides with an experienced driver.'),
('private-van','Private Van with Driver','Group transport with generous passenger space.'),
('hourly-chauffeur','Hourly Chauffeur','A private driver available by the hour.'),
('wedding-car-service','Wedding Car Service','Elegant chauffeur transport for special days.'),
('hotel-transfers','Hotel Transfers','Direct private rides between hotels and destinations.'),
('corporate-transport','Corporate Transport','Reliable ground transport for corporate teams.'),
('cairo-to-alexandria','Cairo to Alexandria','Private intercity chauffeur from Cairo to Alexandria.'),
('cairo-to-hurghada','Cairo to Hurghada','Private long-distance transfer to Hurghada.'),
('cairo-to-sharm','Cairo to Sharm El Sheikh','Comfortable private journey to Sharm El Sheikh.'),
('cairo-to-luxor','Cairo to Luxor','Plan your private chauffeur journey to Luxor.'),
('cairo-to-sokhna','Cairo to Ain Sokhna','Easy private transfers from Cairo to Ain Sokhna.'),
('airport-meet-greet','Airport Meet and Greet','Personal airport reception with optional name sign.'),
('family-car-seat','Family Car Seat Service','Request child seats for safer family journeys.'),
('private-sightseeing','Private Sightseeing','Explore Egypt at your own pace with a driver.'),
('red-sea-transfers','Red Sea Transfers','Private transfers to Egypt’s Red Sea destinations.'),
('egypt-chauffeur-service','Egypt Chauffeur Service','Book a private chauffeur anywhere in Egypt.')
]
AR=[
('انتقالات-المطارات','انتقالات المطارات','خدمة استقبال وتوصيل خاصة من وإلى المطارات في مصر.'),
('مطار-القاهرة','الانتقال من مطار القاهرة','استقبال خاص من مطار القاهرة الدولي.'),
('انتقالات-الإسكندرية','انتقالات الإسكندرية','رحلات خاصة ومريحة من وإلى الإسكندرية.'),
('سائق-خاص-الجيزة','سائق خاص في الجيزة','اكتشف الجيزة مع سائق خاص محترف.'),
('جولات-القاهرة','جولات القاهرة الخاصة','جولات مرنة في القاهرة بسيارة وسائق خاص.'),
('انتقالات-بين-المدن','انتقالات بين المدن','سافر بين المدن المصرية براحة وخصوصية.'),
('انتقالات-الساحل-الشمالي','انتقالات الساحل الشمالي','رحلات خاصة إلى منتجعات الساحل الشمالي.'),
('انتقالات-العين-السخنة','انتقالات العين السخنة','انتقالات من الباب إلى الباب إلى العين السخنة.'),
('انتقالات-الغردقة','انتقالات الغردقة','انتقالات خاصة إلى فنادق ومطار الغردقة.'),
('انتقالات-شرم-الشيخ','انتقالات شرم الشيخ','خدمات سائق خاص في شرم الشيخ.'),
('انتقالات-الأقصر','انتقالات الأقصر','تنقلات خاصة لزيارة الأقصر.'),
('انتقالات-أسوان','انتقالات أسوان','رحلات خاصة ومريحة في أسوان.'),
('سائق-رجال-الأعمال','سائق رجال الأعمال','تنقلات تنفيذية احترافية لرحلات العمل.'),
('انتقالات-العائلات','انتقالات العائلات','سيارات واسعة لرحلات العائلة.'),
('سيارة-SUV-فاخرة','سائق سيارة SUV فاخرة','رحلات مميزة بسيارة SUV وسائق محترف.'),
('فان-خاص-بسائق','فان خاص بسائق','تنقلات المجموعات بمساحة واسعة.'),
('سائق-بالساعة','سائق خاص بالساعة','سيارة وسائق خاص متاحان بالساعة.'),
('سيارة-الأفراح','سيارة الأفراح','خدمة سيارات أنيقة للمناسبات الخاصة.'),
('انتقالات-الفنادق','انتقالات الفنادق','رحلات مباشرة بين الفنادق والوجهات.'),
('نقل-الشركات','نقل الشركات','تنقلات موثوقة لفرق العمل.'),
('القاهرة-الإسكندرية','من القاهرة إلى الإسكندرية','رحلة خاصة من القاهرة إلى الإسكندرية.'),
('القاهرة-الغردقة','من القاهرة إلى الغردقة','انتقال خاص لمسافات طويلة إلى الغردقة.'),
('القاهرة-شرم-الشيخ','من القاهرة إلى شرم الشيخ','رحلة مريحة بسيارة خاصة إلى شرم الشيخ.'),
('القاهرة-الأقصر','من القاهرة إلى الأقصر','خطط رحلتك الخاصة إلى الأقصر.'),
('القاهرة-العين-السخنة','من القاهرة إلى العين السخنة','انتقال خاص سهل من القاهرة إلى العين السخنة.'),
('استقبال-المطار','استقبال المطار','استقبال شخصي في المطار مع لوحة اسم اختيارية.'),
('مقعد-طفل-للسيارة','مقعد طفل للسيارة','اطلب مقعد أطفال لرحلات عائلية أكثر أماناً.'),
('جولات-سياحية-خاصة','جولات سياحية خاصة','اكتشف مصر على راحتك مع سائق خاص.'),
('انتقالات-البحر-الأحمر','انتقالات البحر الأحمر','انتقالات خاصة إلى وجهات البحر الأحمر.'),
('خدمة-سائق-في-مصر','خدمة سائق خاص في مصر','احجز سائقاً خاصاً في أي مكان داخل مصر.')
]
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
    shutil.copy2(ROOT/'chauffeur.html',DIST/'chauffeur.html')
    shutil.copy2(ROOT/'properties.html',DIST/'properties.html')
    (DIST/'ar').mkdir()
    shutil.copy2(ROOT/'ar/index.html',DIST/'ar/index.html')
    shutil.copy2(ROOT/'ar/chauffeur.html',DIST/'ar/chauffeur.html')
    shutil.copy2(ROOT/'ar/properties.html',DIST/'ar/properties.html')
    for legal in ('privacy.html','terms.html'):
        shutil.copy2(ROOT/legal,DIST/legal)
        shutil.copy2(ROOT/'ar'/legal,DIST/'ar'/legal)
    urls=['https://mkxz0.github.io/niledrive/','https://mkxz0.github.io/niledrive/ar/','https://mkxz0.github.io/niledrive/chauffeur.html','https://mkxz0.github.io/niledrive/ar/chauffeur.html','https://mkxz0.github.io/niledrive/properties.html','https://mkxz0.github.io/niledrive/ar/properties.html']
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
