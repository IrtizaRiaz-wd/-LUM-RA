import re
def mc(c):
    c=re.sub(r'/\*.*?\*/','',c,flags=re.S);c=re.sub(r'\s+',' ',c);c=re.sub(r'\s*([{};:,>])\s*',r'\1',c);return c.replace(';}','}')
def mj(j):
    j=re.sub(r'^\s*//.*$','',j,flags=re.M);return re.sub(r'\n\s*','\n',j)
r=lambda p:open(p,encoding='utf8').read()
open('css/style.min.css','w',encoding='utf8').write(mc(r('css/style.css')+r('css/responsive.css')))
open('js/bundle.min.js','w',encoding='utf8').write(''.join(mj(r(f'js/{n}.js'))+'\n' for n in ['products','cart','wishlist','main']))
for n in ['filters','product','validation','cart-page','wishlist-page','routine']:open(f'js/{n}.min.js','w',encoding='utf8').write(mj(r(f'js/{n}.js')))
