import json, importlib

SECTIONS = [
    ('sec1-2','data_sec1_2','sec 1,2'),
    ('sec3-5','data_sec3_5','sec 3–5'),
    ('sec6','data_sec6','sec 6'),
    ('sec7-8','data_sec7_8','sec 7,8'),
    ('sec9','data_sec9','sec 9'),
    ('sec10','data_sec10','sec 10'),
]
NAMES={'mcq':'MCQ','fill':'أكمل','short':'Short note','oral':'شفوي'}
SEC_NAMES={}

def qi(q):
    t=q['t']
    s='<details class="qi"><summary><span class="badge %s">%s</span> %s</summary><div class="qib">'%(t,NAMES[t],q['q'])
    if t=='mcq' and q.get('o'):
        s+='<ol class="oplist">'+''.join('<li>%s</li>'%o for o in q['o'])+'</ol>'
    s+='<details class="ansd"><summary>وريني الإجابة</summary><div class="ans show"><div>%s</div>'%q['aText']
    if q.get('ref'): s+='<div class="ref">%s</div>'%q['ref']
    s+='</div></details></div></details>'
    return s

TPL='''<!doctype html>
<html lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>@@TITLE@@</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="top"><div class="in"><a class="back" href="index.html">‹ الرئيسية</a><div class="ttl">@@AR@@</div></div></header>
<div class="wrap">
<div class="sect-title"><div class="ar-name">@@AR@@</div><div class="en-name">@@EN@@</div></div>
<div class="tools">
<button class="btn amber" id="quizOpen">امتحن نفسي · @@QCOUNT@@ سؤال</button>
<button class="btn" id="revealAll">افتح الشرح كله</button>
</div>
<div id="quizWrap" style="display:none">
<div class="chips" id="chips">
<button class="chip on" data-f="all">الكل</button>
<button class="chip" data-f="mcq">MCQ</button>
<button class="chip" data-f="fill">أكمل</button>
<button class="chip" data-f="short">Short note</button>
<button class="chip" data-f="oral">شفوي</button>
</div>
<div id="quiz"></div>
<div class="tools"><button class="btn" id="shuffle">خلط الأسئلة: مقفول</button><button class="btn ghost" id="quizClose">اقفل الامتحان</button></div>
</div>
<h2>النقط والشرح</h2>
<p class="note">كل نقطة زي ما هي في الملف، وتحتها تفرعات الأسئلة اللي ممكن تيجي عليها. دوس على النقطة تفتح، ودوس على السؤال، وبعدين «وريني الإجابة».</p>
@@BODY@@
<div class="tools">@@NAV@@</div>
<footer>Practical forensic revision 2027 · sec 1 to 10 · BY/DR YOMNA</footer>
</div>
<script id="qbank" type="application/json">@@BANK@@</script>
<script src="assets/quiz.js"></script>
<script>
(function(){
 var qo=document.getElementById('quizOpen'),qw=document.getElementById('quizWrap'),qc=document.getElementById('quizClose');
 qo.onclick=function(){qw.style.display='block';qw.scrollIntoView({behavior:'smooth',block:'start'});};
 qc.onclick=function(){qw.style.display='none';window.scrollTo({top:0,behavior:'smooth'});};
})();
</script>
</body>
</html>
'''

def page(sec):
    pts=sec['points']
    qcount=sum(len(p.get('qs',[])) for p in pts)
    body=''
    for i,p in enumerate(pts,1):
        qs=p.get('qs',[])
        qh=''
        if qs:
            qh='<div class="qs"><div class="qs-h">تفرعات الأسئلة اللي ممكن تيجي على النقطة دي · %d</div>%s</div>'%(len(qs),''.join(qi(q) for q in qs))
        body+='<details class="blk" id="p%d"><summary>%s</summary><div class="body">%s%s</div></details>\n'%(i,p['h'],p['body'],qh)
    bank=[]
    for p in pts:
        for q in p.get('qs',[]):
            d=dict(q); d['p']=p['h']; bank.append(d)
    idx=[s[0] for s in SECTIONS]
    pos=idx.index(sec['id'])
    nav=''
    if pos>0: nav+='<a class="btn" href="%s.html">‹ %s</a>'%(SECTIONS[pos-1][0],SEC_NAMES.get(SECTIONS[pos-1][0],''))
    if pos<len(SECTIONS)-1: nav+='<a class="btn" href="%s.html">%s ›</a>'%(SECTIONS[pos+1][0],SEC_NAMES.get(SECTIONS[pos+1][0],''))
    out=(TPL.replace('@@TITLE@@',sec['ar']+' — '+sec['en'])
           .replace('@@AR@@',sec['ar'])
           .replace('@@EN@@',sec['en'])
           .replace('@@QCOUNT@@',str(qcount))
           .replace('@@BODY@@',body)
           .replace('@@NAV@@',nav)
           .replace('@@BANK@@',json.dumps(bank,ensure_ascii=False)))
    return out

def index_html(secs):
    cards=''
    for s in secs:
        cards+='''<a class="card" href="%s.html"><div class="num">%s</div><div class="name">%s</div><div class="desc">%s</div><div class="tags"><span class="tag">%d نقطة</span><span class="tag">%d سؤال</span></div></a>\n'''%(
            s['id'],s['num'],s['ar'],s['en'],len(s['points']),sum(len(p.get('qs',[])) for p in s['points']))
    import gen_pics as G
    pics='''<a class="card" href="pics-hair.html"><div class="num">صور · 1</div><div class="name">الألياف والشعر</div><div class="desc">قطن، كتان، صوف + أشكال الشعر البشري والحيواني والجذور</div><div class="tags"><span class="tag">%d صورة</span></div></a>
<a class="card" href="pics-blood.html"><div class="num">صور · 2</div><div class="name">الدم والسائل المنوي</div><div class="desc">كريستالات الدم، كرات الدم، الحيوانات المنوية</div><div class="tags"><span class="tag">%d صورة</span></div></a>
<a class="card" href="pics-firearm.html"><div class="num">صور · 3</div><div class="name">الأسلحة والذخيرة</div><div class="desc">السلاح الأملس والمشخن، البارود، الطلقات والخراطيش</div><div class="tags"><span class="tag">%d صورة</span></div></a>
'''%(len(G.HAIR),len(G.BLOOD),len(G.SMOOTH)+len(G.RIFLED))
    return '''<!doctype html>
<html lang="ar">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Practical forensic revision 2027 — sec 1 to 10</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<div class="wrap">
<div class="hero">
<div class="kicker">Practical forensic revision 2027</div>
<h1>مراجعة الفورنسيك العملية</h1>
<div class="sub">sec 1 to 10 · BY/DR YOMNA</div>
<div class="meta">كل نقطة زي ما هي في الملف · وتحتها تفرعات الأسئلة · وصور تتسأل عليها</div>
</div>
<h2>الأقسام</h2>
<div class="grid">
'''+cards+'''</div>
<h2>الصور — ده إيه؟</h2>
<div class="grid">
'''+pics+'''</div>
<h2>إزاي تذاكر من هنا</h2>
<div class="card">
<p>1. افتح القسم، واقرا النقطة.</p>
<p>2. افتح تفرعات الأسئلة اللي تحتها، وجاوب قبل ما تدوس «وريني الإجابة».</p>
<p>3. في آخر كل قسم فيه زر «امتحن نفسي» بيديك سؤال واحد في المرة، وتقدر تختار MCQ بس أو أكمل بس أو شفوي بس.</p>
<p>4. صفحة الصور: الصورة لوحدها، وانت تقول اسمها، وبعدين تكشف.</p>
</div>
<footer>Practical forensic revision 2027 · sec 1 to 10 · BY/DR YOMNA</footer>
</div>
</body>
</html>
'''

def main():
    secs=[]
    for sid,mod,label in SECTIONS:
        try: m=importlib.import_module(mod)
        except ModuleNotFoundError: continue
        secs.append(m.SEC)
    SEC_NAMES={s['id']:s['ar'] for s in secs}
    globals()['SEC_NAMES']=SEC_NAMES
    for s in secs:
        open(s['id']+'.html','w').write(page(s))
        print('wrote',s['id']+'.html',len(s['points']),'points',sum(len(p.get('qs',[])) for p in s['points']),'questions')
    open('index.html','w').write(index_html(secs))
    print('wrote index.html with',len(secs),'sections')

if __name__=='__main__': main()
