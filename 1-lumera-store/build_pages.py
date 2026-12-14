import json
SITE="https://lumera.example"  # change once; re-run this script
NAV=[("index.html","Home"),("shop.html","Shop"),("skincare.html","Skincare"),("makeup.html","Makeup"),("about.html","About"),("blog.html","Beauty Journal"),("contact.html","Contact")]
def head(file,title,desc,schema,og="images/banners/lumera-og-share.png",robots=""):
    url=f"{SITE}/{'' if file=='index.html' else file}"
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{robots}
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="LUMÉRA"><meta property="og:locale" content="en_US"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/{og}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{SITE}/{og}">
<meta name="theme-color" content="#41483A"><link rel="icon" href="images/icons/favicon.svg" type="image/svg+xml"><link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap-grid.min.css">
<link rel="stylesheet" href="css/style.min.css">
<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script></head><body>'''
ICON=lambda d:f'<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">{d}</svg>'
def header(cur):
    links="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="wrap bar"><a class="logo" href="index.html" aria-label="LUMÉRA home">LUMÉRA</a>
<nav class="nav" aria-label="Main">{links}</nav><div class="tools">
<a class="icon-btn" href="shop.html" aria-label="Search products">{ICON('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>')}</a>
<button class="icon-btn" type="button" aria-label="Account (demonstration only)">{ICON('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>')}</button>
<a class="icon-btn" href="wishlist.html" aria-label="Wishlist">{ICON('<path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/>')}<span class="badge" data-wish-count hidden>0</span></a>
<a class="icon-btn" href="cart.html" aria-label="Shopping bag">{ICON('<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>')}<span class="badge" data-cart-count hidden>0</span></a>
<button class="icon-btn menu-btn" type="button" data-menu aria-expanded="false" aria-label="Toggle menu">{ICON('<path d="M4 7h16M4 12h16M4 17h16"/>')}</button></div></div></header>'''
def footer(extra=""):
    col=lambda t,items:f'<div><h2>{t}</h2><ul>'+"".join(f'<li><a href="{h}">{l}</a></li>' for h,l in items)+'</ul></div>'
    return f'''<footer class="site-footer"><div class="wrap"><div class="fgrid"><div><a class="logo" href="index.html">LUMÉRA</a><p>The Art of Skincare. Thoughtfully selected skincare and beauty essentials.</p></div>
{col("Shop",[("shop.html","All products"),("skincare.html","Skincare"),("makeup.html","Makeup"),("wishlist.html","Wishlist")])}
{col("Learn",[("blog.html","Beauty Journal"),("faq.html","FAQ"),("routine.html","Routine finder"),("about.html","About LUMÉRA")])}
{col("Help",[("contact.html","Contact"),("cart.html","Shopping bag")])}</div>
<p class="legal">© LUMÉRA. LUMÉRA is a fictional demonstration brand. Checkout, accounts and payments are simulated. Information on this site is not medical advice.</p></div></footer>
<script src="js/bundle.min.js" defer></script>{extra}</body></html>'''
