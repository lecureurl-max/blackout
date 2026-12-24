s=open('/home/user/tete-en-lair/index.html').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
css=open('deco.css').read()
i=s.index('</style>');s=s[:i]+css+'\n'+s[i:]
rep('<body>','<body>\n<div class="deco" aria-hidden="true"><b class="d1"></b><b class="d2"></b><b class="d3"></b><b class="d4"></b></div>')
rep('<button class="g-card g-theme" data-go="themes">','<button class="g-card g-theme" data-go="themes"><i class="tart" aria-hidden="true"></i>')
rep('''aria-pressed="${t.id===skin}">${t.id===skin?'<span class="ck">''','''aria-pressed="${t.id===skin}"><i class="tart" aria-hidden="true"></i>${t.id===skin?'<span class="ck">''')
open('jeu.html','w').write(s)          # version qui ira dans le jeu
open('essai.html','w').write(s.replace('<link rel="stylesheet" href="fonts/fonts.css">\n',''))
print(len(s)//1024,'Ko')
