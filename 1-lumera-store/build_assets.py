import re,json,pathlib
src=open('js/products.js',encoding='utf8').read()
prods=re.findall(r'slug:"([^"]+)",name:"[^"]+",cat:"([^"]+)".*?color:"(#[0-9A-Fa-f]{6})"',src)
def shape(cat,c):
    if cat in("Cleansers","Face masks"):  # tube
        return f'<path d="M300 220h200l30 80v330a40 40 0 0 1-40 40H310a40 40 0 0 1-40-40V300z" fill="{c}"/><rect x="330" y="170" width="140" height="60" rx="14" fill="#41483A"/><rect x="320" y="380" width="160" height="110" rx="10" fill="#FAF8F3"/>'
    if cat in("Serums","Toners"):  # dropper/bottle
        return f'<rect x="340" y="140" width="120" height="70" rx="30" fill="#41483A"/><rect x="375" y="200" width="50" height="60" fill="#282824"/><rect x="290" y="255" width="220" height="400" rx="40" fill="{c}"/><rect x="315" y="400" width="170" height="130" rx="10" fill="#FAF8F3"/>'
    if cat in("Moisturizers","Sunscreens"):  # jar/tube
        return f'<rect x="250" y="290" width="300" height="70" rx="22" fill="#41483A"/><rect x="260" y="350" width="280" height="260" rx="40" fill="{c}"/><rect x="290" y="420" width="220" height="100" rx="10" fill="#FAF8F3"/>'
    return f'<rect x="355" y="200" width="90" height="140" rx="12" fill="#282824"/><rect x="340" y="330" width="120" height="260" rx="14" fill="{c}"/><rect x="350" y="440" width="100" height="70" rx="8" fill="#FAF8F3"/>'
for slug,cat,c in prods:
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800"><rect width="800" height="800" fill="#F0E9DD"/><ellipse cx="400" cy="680" rx="230" ry="26" fill="#282824" opacity=".08"/>{shape(cat,c)}<text x="400" y="475" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#41483A" letter-spacing="4">LUMÉRA</text></svg>'
    pathlib.Path(f'images/products/{slug}.svg').write_text(svg,encoding='utf8')
def scene(name,folder,bg,w,h,items):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{items}</svg>'
    pathlib.Path(f'images/{folder}/{name}.svg').write_text(svg,encoding='utf8')
scene('lumera-skincare-collection-hero','hero','#E8CFCB',1200,1400,'<circle cx="820" cy="420" r="330" fill="#F0E9DD"/><rect x="300" y="520" width="220" height="560" rx="40" fill="#A7AD91"/><rect x="350" y="440" width="120" height="90" rx="30" fill="#41483A"/><rect x="560" y="700" width="300" height="380" rx="50" fill="#41483A"/><rect x="600" y="640" width="220" height="70" rx="22" fill="#FAF8F3"/><rect x="900" y="820" width="140" height="260" rx="20" fill="#FAF8F3"/><rect x="0" y="1080" width="1200" height="320" fill="#F0E9DD"/>')
for n,c in [('cleansers','#A7AD91'),('serums','#E8B96A'),('moisturizers','#F0E9DD'),('makeup','#A8544B')]:
    scene(f'{n}-category','categories','#E8CFCB',600,600,f'<circle cx="300" cy="300" r="200" fill="#FAF8F3"/><rect x="230" y="190" width="140" height="260" rx="30" fill="{c}"/><rect x="262" y="150" width="76" height="50" rx="14" fill="#41483A"/>')
scene('lumera-promo-banner','banners','#41483A',1400,560,'<circle cx="1150" cy="280" r="220" fill="#A7AD91" opacity=".5"/><rect x="1060" y="150" width="180" height="300" rx="30" fill="#FAF8F3"/>')
for i,(n,c) in enumerate([('skincare-routine-guide','#A7AD91'),('sunscreen-daily-habit','#F2D8A0'),('serum-how-to-use','#E8CFCB')]):
    scene(n,'blog',c,800,520,'<circle cx="400" cy="260" r="150" fill="#FAF8F3" opacity=".7"/>')
pathlib.Path('images/icons/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#41483A"/><text x="32" y="44" text-anchor="middle" font-family="Georgia,serif" font-size="36" fill="#FAF8F3">L</text></svg>')
pathlib.Path('images/banners/lumera-og-share.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630"><rect width="1200" height="630" fill="#41483A"/><text x="600" y="320" text-anchor="middle" font-family="Georgia,serif" font-size="110" fill="#FAF8F3" letter-spacing="14">LUMÉRA</text><text x="600" y="400" text-anchor="middle" font-family="Georgia,serif" font-size="36" fill="#E8CFCB">The Art of Skincare.</text></svg>')
