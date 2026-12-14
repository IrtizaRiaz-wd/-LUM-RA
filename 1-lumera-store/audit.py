import re,os,glob,json
from collections import Counter
SITE="https://lumera.example";fs=sorted(glob.glob("*.html"));T={};D={};issues=[];rows=[]
sm=open("sitemap.xml",encoding="utf8").read();sm_urls=re.findall("<loc>(.*?)</loc>",sm)
for f in fs:
    h=open(f,encoding="utf8").read();g=lambda p:(re.search(p,h) or [None,""])[1]
    ti,de,ca=g("<title>(.*?)</title>"),g('name="description" content="(.*?)"'),g('rel="canonical" href="(.*?)"')
    noidx='content="noindex' in h;n1=len(re.findall("<h1",h))
    ids=re.findall(r'\sid="([^"]+)"',h);dup=[k for k,v in Counter(ids).items() if v>1]
    imgs=re.findall("<img[^>]*>",h);bad=[i for i in imgs if "alt=" not in i or "width=" not in i or "height=" not in i]
    if ti in T:issues.append(f"{f}: duplicate title");T[ti]=f
    if de in D:issues.append(f"{f}: duplicate description");D[de]=f
    if n1!=1:issues.append(f"{f}: {n1} H1")
    if dup:issues.append(f"{f}: duplicate ids {dup}")
    if bad:issues.append(f"{f}: images missing alt/width/height")
    exp=SITE+"/"+("" if f=="index.html" else f)
    if ca!=exp:issues.append(f"{f}: canonical {ca} != {exp}")
    if not noidx and f!="product.html" and exp not in sm_urls:issues.append(f"{f}: indexable but not in sitemap")
    if noidx and exp in sm_urls:issues.append(f"{f}: noindex but in sitemap")
    for m in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>',h):
        try:json.loads(m)
        except Exception as e:issues.append(f"{f}: bad JSON-LD")
    for r in re.findall(r'(?:src|href)="([^"]+)"',h):
        if re.match(r"(https?:|#|mailto:|data:)",r):continue
        p=r.split("#")[0].split("?")[0]
        if p and not os.path.exists(p):issues.append(f"{f}: broken local reference {r}")
    if "localhost" in h:issues.append(f"{f}: localhost")
    rows.append((f,len(ti),len(de),n1,"noindex" if noidx else "index"))
for u in sm_urls:
    p=u.replace(SITE+"/","") or "index.html"
    if not os.path.exists(p):issues.append(f"sitemap URL missing file: {u}")
print("| Page | Title chars | Desc chars | H1 | Robots |\n|---|---|---|---|---|");[print(f"| {a} | {b} | {c} | {d} | {e} |") for a,b,c,d,e in rows]
print("\nISSUES:",issues or "none")
