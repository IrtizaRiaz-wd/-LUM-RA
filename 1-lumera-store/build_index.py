from build_pages import *
org={"@type":"Organization","@id":SITE+"/#org","name":"LUMÉRA","url":SITE+"/","logo":SITE+"/images/icons/favicon.svg","slogan":"The Art of Skincare."}
schema={"@context":"https://schema.org","@graph":[org,{"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"LUMÉRA","publisher":{"@id":SITE+"/#org"}}]}
cat=lambda h,n,i,a:f'<a class="cat" href="{h}"><img src="images/categories/{i}-category.svg" alt="{a}" width="600" height="600" loading="lazy"><span>{n}</span></a>'
j=lambda i,t,d,h:f'<a class="j-card" href="{h}"><img src="images/blog/{i}.svg" alt="{t} illustration" width="800" height="520" loading="lazy"><h3>{t}</h3><p>{d}</p></a>'
body=f'''{head("index.html","LUMÉRA - Premium Skincare & Beauty Essentials","Discover LUMÉRA's premium skincare and beauty essentials. Explore cleansers, serums, moisturizers and carefully selected products for your daily routine.",schema)}
{header("index.html")}<main id="main">
<section class="wrap hero"><div><h1>Discover the Art of Beautiful Skin.</h1><p class="lead">Thoughtfully selected skincare and beauty essentials designed to make every routine feel extraordinary.</p>
<div class="hero-btns"><a class="btn btn-olive" href="shop.html">Explore Collection</a><a class="btn btn-line" href="routine.html">Discover Your Routine</a></div></div>
<div class="hero-img"><img src="images/hero/lumera-skincare-collection-hero.svg" alt="LUMÉRA premium skincare collection on a cream vanity" width="1200" height="1400" fetchpriority="high"></div></section>
<section class="section"><div class="wrap"><h2>Shop by category</h2><div class="grid g4">
{cat("shop.html#cleansers","Face cleansers","cleansers","LUMÉRA face cleanser tube")}{cat("shop.html#serums","Facial serums","serums","Facial serum dropper bottle")}{cat("skincare.html","Moisturizers","moisturizers","Daily moisturizing cream jar")}{cat("makeup.html","Makeup","makeup","LUMÉRA makeup essentials")}</div></div></section>
<section class="section alt"><div class="wrap"><div class="section-head"><h2>Bestselling skincare products</h2><a href="shop.html">View all skincare products</a></div><div class="grid g4" id="bestsellers"></div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>New arrivals</h2><a href="shop.html">Shop the full beauty collection</a></div><div class="grid g4" id="new-arrivals"></div></div></section>
<section class="section alt"><div class="wrap split"><div><h2>Our philosophy: fewer, better steps</h2><p>LUMÉRA is built around a simple idea: a good skincare routine should be short enough to keep. We select skincare essentials for how they feel, how they layer and how easily they fit into a daily skincare routine.</p><p>Every product page lists its full ingredients and how to use it, so you can decide with the facts in front of you.</p><a class="btn btn-line" href="about.html">Read our story</a></div>
<img src="images/banners/lumera-promo-banner.svg" alt="Deep olive LUMÉRA brand panel with a product bottle" width="1400" height="560" loading="lazy" style="border-radius:18px"></div></section>
<section class="section"><div class="wrap"><h2>Shop by skincare concern</h2><div class="grid g3">
<a class="pill" href="shop.html#dryness"><h3>Dryness</h3><p>Hydrating moisturizer and serum picks for skin that feels tight.</p></a>
<a class="pill" href="shop.html#oil-balance"><h3>Oil balance</h3><p>Light gels and a balancing toner for oily and combination skin.</p></a>
<a class="pill" href="shop.html#daily-protection"><h3>Daily protection</h3><p>Sunscreen that wears comfortably under makeup.</p></a></div></div></section>
<section class="section alt" id="routine"><div class="wrap split"><div><h2>A simple daily skincare routine</h2><p>Start with these four steps and adjust for your skin type. Suggestions are general guidance, not medical advice.</p><a class="btn btn-olive" href="article.html">Read the routine guide</a></div>
<ol class="steps"><li><strong>Cleanse.</strong> Remove the day or the night with a face cleanser.</li><li><strong>Treat.</strong> Add a facial serum for hydration or brightness.</li><li><strong>Moisturize.</strong> Seal in moisture with a hydrating moisturizer.</li><li><strong>Protect.</strong> Finish mornings with sunscreen.</li></ol></div></section>
<section class="section"><div class="wrap"><div class="promo"><h2>Free delivery on orders over $60</h2><p>Demonstration offer for this fictional store. No orders are processed.</p><a class="btn" href="shop.html">Shop skincare essentials</a></div></div></section>
<section class="section alt"><div class="wrap"><h2>What customers could say</h2><p class="note">Sample feedback written for this demonstration. These are not real customer reviews.</p><div class="grid g3">
<blockquote><p>The cleanser feels gentle and rinses clean.</p><footer>Sample feedback</footer></blockquote><blockquote><p>A sunscreen that sits comfortably under makeup.</p><footer>Sample feedback</footer></blockquote><blockquote><p>Simple routine, clear instructions, easy to stick with.</p><footer>Sample feedback</footer></blockquote></div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>From the Beauty Journal</h2><a href="blog.html">All journal articles</a></div><div class="grid g3">
{j("skincare-routine-guide","How to build a skincare routine","A beginner-friendly order of steps.","blog.html")}{j("sunscreen-daily-habit","Benefits of daily sunscreen","Why SPF belongs in every morning.","blog.html")}{j("serum-how-to-use","How to use facial serums","Where serum fits in your routine.","blog.html")}</div></div></section>
<section class="section"><div class="wrap"><div class="news"><h2>Join the LUMÉRA list</h2><p>Routine tips and new arrivals, sent occasionally.</p>
<form data-newsletter novalidate><label for="nl" class="visually-hidden" style="position:absolute;left:-999px">Email address</label><input id="nl" type="email" placeholder="you@example.com" required autocomplete="email"><button class="btn btn-olive" type="submit">Subscribe</button><p data-msg role="status" class="note" style="width:100%;margin:.4rem auto 0"></p></form></div></div></section>
<section class="section alt"><div class="wrap"><h2>Inspired by your shelf</h2><div class="gallery">
{"".join(f'<img src="images/products/{s}.svg" alt="{a}" width="800" height="800" loading="lazy">' for s,a in [("gentle-cloud-face-cleanser","Gentle Cloud face cleanser"),("radiance-vitamin-c-facial-serum","Radiance Vitamin C facial serum"),("barrier-care-hydrating-moisturizer","Barrier Care hydrating moisturizer"),("daily-shield-sunscreen-spf50","Daily Shield sunscreen"),("overnight-recovery-face-mask","Overnight Recovery face mask"),("nourishing-lip-balm","Nourishing lip balm")])}</div></div></section>
<section class="section"><div class="wrap"><h2>Common questions</h2>
<details><summary>Is LUMÉRA a real store?</summary><p>No. LUMÉRA is a fictional demonstration brand, and checkout is simulated.</p></details>
<details><summary>How do I choose products for my skin type?</summary><p>Browse the <a href="shop.html">shop</a> and filter by skin type, or read about skin types in the <a href="blog.html">Beauty Journal</a>.</p></details>
<details><summary>Can I save products for later?</summary><p>Yes. Use the heart on any product and find them on your <a href="wishlist.html">wishlist</a>.</p></details>
<p><a href="faq.html">See all frequently asked questions</a></p></div></section>
</main>{footer()}'''
open("index.html","w",encoding="utf8").write(body)
