import re
s=open('/home/user/tete-en-lair/index.html').read()
css=open('deco.css').read()
i=s.index('/* ===== décors ===== */');j=s.index('</style>',i);s=s[:i]+css.lstrip()+'\n'+s[j:]
new='<div class="deco" aria-hidden="true"><b class="d1"></b><b class="d2"></b><b class="d3"></b><b class="d4"></b>'+''.join(f'<i class="s{n}"><u></u></i>' for n in range(1,9))+'</div>'
s,n=re.subn(r'<div class="deco" aria-hidden="true">.*?</div>',lambda m:new,s);assert n==1
open('jeu.html','w').write(s);print(len(s)//1024,'Ko')
