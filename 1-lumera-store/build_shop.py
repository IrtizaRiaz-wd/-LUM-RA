from build_pages import *
import re,json
cats=["Cleansers","Serums","Moisturizers","Sunscreens","Toners","Face masks","Lip care","Makeup"]
def crumbs(items):return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+"/"+u} for i,(n,u) in enumerate(items)]}
def listing(file,title,desc,h1,intro,scope,options,bc):
    opts='<option value="">All categories</option>'+"".join(f'<option>{c}</option>' for c in options)
    ctl=f'''<form id="filters" aria-label="Filter and sort products"><div><label for="q">Search products</label><input id="q" name="q" type="search" placeholder="Search by name or type"></div>
<div><label for="cat">Category</label><select id="cat" name="cat">{opts}</select></div>
<div><label for="skin">Skin type</label><select id="skin" name="skin"><option value="">All skin types</option><option>Dry</option><option>Oily</option><option>Combination</option><option>Normal</option><option>Sensitive</option></select></div>
<div><label for="price">Price</label><select id="price" name="price"><option value="0">Any price</option><option value="25">Under $25</option><option value="35">Under $35</option><option value="50">Under $50</option></select></div>
<div><label for="sort">Sort by</label><select id="sort" name="sort"><option value="popular">Popularity</option><option value="newest">Newest arrivals</option><option value="price-asc">Price: low to high</option><option value="price-desc">Price: high to low</option></select></div><button class="btn btn-line btn-sm" type="reset">Reset</button></form>'''
    html=f'''{head(file,title,desc,{"@context":"https://schema.org","@graph":[crumbs(bc)]})}{header(file)}<main id="main"><div class="wrap"><div class="page-head"><h1>{h1}</h1><p>{intro}</p></div>{ctl}
<p id="count" role="status" class="note"></p><div class="grid g4" id="grid" data-scope="{scope}"></div><div id="empty" hidden><h2>No products match</h2><p>Try another search or <a href="{file}">clear your filters</a>.</p></div>
<section class="section"><h2>Build a routine around your skin type</h2><p>New to skincare? Read how to <a href="blog.html">build a skincare routine</a> or browse <a href="faq.html">frequently asked questions</a>.</p></section></div></main>{footer('<script src="js/filters.min.js" defer></script>')}'''
    open(file,"w",encoding="utf8").write(html)
listing("shop.html","Shop Skincare & Beauty Products | LUMÉRA","Shop LUMÉRA's skincare online store: face cleansers, facial serums, moisturizers, sunscreen and makeup. Filter by skin type and price to find your essentials.","Explore Our Skincare &amp; Beauty Collection.","Search, filter and sort cleansers, serums, moisturizers, sunscreen and makeup.","all",cats,[("Home","index.html"),("Shop","shop.html")])
listing("skincare.html","Skincare Essentials: Cleansers, Serums & More | LUMÉRA","Explore premium skincare products from LUMÉRA, including face cleansers, facial serums, hydrating moisturizers and sunscreen for your daily skincare routine.","Thoughtfully Selected Skincare Essentials.","Cleansers, serums, moisturizers, sunscreens, toners and masks for a simple daily skincare routine.","skincare",cats[:6],[("Home","index.html"),("Skincare","skincare.html")])
listing("makeup.html","Makeup & Lip Care: Beauty Essentials | LUMÉRA","Discover LUMÉRA makeup and lip care: a velvet matte lipstick, a natural glow skin tint and a nourishing lip balm to complete your beauty essentials.","Beauty That Celebrates Your Style.","Makeup and lip care that sit comfortably alongside your skincare.","makeup",["Lip care","Makeup"],[("Home","index.html"),("Makeup","makeup.html")])
pd=head("product.html","LUMÉRA Skincare & Beauty Product | LUMÉRA","View product details, ingredients, benefits and usage instructions for LUMÉRA skincare and beauty products. Add to your bag or save to your wishlist.",{"@context":"https://schema.org","@type":"WebPage","name":"LUMÉRA product"})
pd=pd.replace('</head>','<script type="application/ld+json" id="product-ld">{}</script></head>')
ps='<script src="js/product.min.js" defer></script>'
body=f'{pd}{header("shop.html")}<main id="main"><div class="wrap" id="product"><h1>Product details</h1><p>Loading product…</p><noscript><p>Enable JavaScript to view product details, or <a href="shop.html">browse the shop</a>.</p></noscript></div></main>{footer(ps)}'
open("product.html","w",encoding="utf8").write(body)
