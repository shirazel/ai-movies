# בונה את מצגת-סרטונים.html: לוקח את המנוע והעיצוב של מצגת סדנה 2 (נובמבר),
# ומחליף בו את בלוק הנתונים בתוכן של שקפים.js. מריצים אחרי כל שינוי בשקפים.js.
# מפגש 2: מריצים עם הפרמטר 2 (בניית-מצגת.py 2). הוא קורא את שקפים-2.js ובונה את מצגת-מפגש-2.html.
import os, re, base64, sys

PART = sys.argv[1] if len(sys.argv) > 1 else '1'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, 'סדנאות נובמבר', 'סדנה 2 - טפסים ואוטומציות', 'מצגת-סדנה-2.html')
DATA = os.path.join(HERE, 'שקפים.js' if PART == '1' else 'שקפים-2.js')
# שמות באנגלית, כדי שהקישורים ב-GitHub Pages יהיו באנגלית
OUT = os.path.join(HERE, 'lesson-1.html' if PART == '1' else 'lesson-2.html')

HERO = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(HERE, 'media', 'שער.jpg'), 'rb').read()).decode()

lines = open(SRC, encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('var RECORDING'))
end = next(i for i, l in enumerate(lines) if l.startswith('/* ===== מכאן והלאה'))
data = open(DATA, encoding='utf-8').read()
html = '\n'.join(lines[:start] + [data] + lines[end:])

def swap(old, new, count=1):
    global html
    assert html.count(old) == count, ('לא נמצא', old[:60])
    html = html.replace(old, new)

swap("<title>מגיליון לקטלוג חי, חלק ב'</title>", "<title>יצירת סרטונים עם AI</title>")
swap("סדרת סדנאות נובמבר · חלק ב\\'", "השתלמות תקשוב מחוז ירושלים · שלומי")
if PART == '1':
    swap("<h1>מגיליון לקטלוג <span class=\"mark\">חי</span> עם AI</h1><div class=\"part2\">חלק ב\\': טפסים ואוטומציות</div>",
         "<h1>יצירת <span class=\"mark\">סרטונים</span> עם AI</h1>")
    swap("<p class=\"sub\">האתר כותב לגיליון: טופס הרשמה בתוך הקטלוג, וסקריפט ראשון שמדביקים בעצמכם.</p>",
         "<p class=\"sub\">סטוריבורד, תמונות, הנפשה ועריכה: מרעיון לסרטון שמציג את המיזם.</p>")
else:
    swap("<h1>מגיליון לקטלוג <span class=\"mark\">חי</span> עם AI</h1><div class=\"part2\">חלק ב\\': טפסים ואוטומציות</div>",
         "<h1>מקטעים <span class=\"mark\">לסרטון</span></h1><div class=\"part2\">מפגש 2: עריכה ב-Google Vids</div>")
    swap("<p class=\"sub\">האתר כותב לגיליון: טופס הרשמה בתוך הקטלוג, וסקריפט ראשון שמדביקים בעצמכם.</p>",
         "<p class=\"sub\">מחברים את הקטעים, משדרגים עם Omni, מוזיקה וטקסט, ומייצאים סרטון מוכן.</p>")
# השער: סרטון הקלאפר (media/שער.mp4), והתמונה הראשונה שלו (media/שער.jpg) מאחוריו עד שהוא נטען.
# הסרטון מתנגן פעם אחת בכל כניסה לשקף הפתיחה.
HERO_HTML = ('<div class="pic" style="background-image:url(' + HERO + ')"><video src="media/שער.mp4" autoplay muted loop playsinline></video></div>' if PART == '1'
             # מפגש 2: הילדה מחבקת את הלוגו של Vids
             else '<div class="pic" style="background-image:url(media/ילדה%20מחבקת%20אייקון%20וידאו%20בשקיעה.png);background-position:center 30%"></div>')
html, n = re.subn(r'<div class="pic" style="background-image:url\(data:image/jpeg;base64,[^)]*\)"></div>',
                  lambda m: HERO_HTML, html, count=1)
assert n == 1, 'לא נמצאה תמונת הפתיחה'
# טקסט גדול בכל המצגת, שיראו מרחוק (בכיתה, לא בזום)
BIG = '''
.eyebrow{font-size:42px}
.lede{font-size:46px}
.hero .sub{font-size:48px}
.hero .meta{font-size:38px}
.agenda b{font-size:64px}
.agenda span{font-size:40px}
.steps li{font-size:50px;gap:30px}
.steps li::before{flex:0 0 70px;height:70px;font-size:38px}
.card h4{font-size:54px}
.card p{font-size:44px}
.trio{margin-top:40px}
.screen .bar{font-size:48px;padding:20px 30px}
.screen .body{padding:30px}
.screen .body>div{font-size:46px!important;line-height:1.55!important}
.caption{font-size:50px;margin-top:24px}
.caption em{font-size:42px}
.prompt .top span{font-size:36px}
.prompt pre{font-size:38px;line-height:1.5}
.copy{font-size:34px}
.big-moment .beats div{font-size:56px}
.about .bio p{font-size:35px;line-height:1.5}
.about .bio h3{font-size:42px}
.about .ray a{font-size:36px}
.idea span{font-size:42px}
.lgroup h4{font-size:40px}
.lgroup a{font-size:38px}
.pmodal .prompt pre{font-size:34px}
'''
swap('</style>', BIG + '</style>')
# גופן: Heebo בכל המצגת
swap('<link href="https://fonts.googleapis.com/css2?family=Assistant:wght@300;400;600;700;800&display=swap" rel="stylesheet">', '<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">')
swap("--lm-font:'Assistant','Heebo',sans-serif", "--lm-font:'Heebo','Assistant',sans-serif")

# שקף הסטוריבורד: הפרומפט ארוך, כתב קטן יותר כדי שייכנס בלי גלילה
swap('</style>', '.long .prompt pre{font-size:27px;line-height:1.4}\n.long .steps li{font-size:42px}\n</style>')
# שקף הדוגמאות: שלושה סרטונים זה לצד זה, בלי חצים ביניהם
swap('</style>', '.ex .trio{grid-template-columns:1fr 80px 1fr;width:100%;max-width:1500px;margin-inline:auto}\n.one .trio{grid-template-columns:1fr;max-width:1000px}\n.ex .trio .arrow{visibility:hidden}\n.ex .screen .bar{text-align:center}\n.ex .trio>div{min-width:0}\n.ex .screen .body{padding:0;background:#000}\n.ex .trio iframe{display:block;width:100%;height:540px;border:0;background:#000}\n.ex .trio video{display:block;width:100%;height:540px;object-fit:contain;background:#000}\n</style>')
swap('</style>', '.hero .pic{position:relative;overflow:hidden}\n.hero .pic video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}\n</style>')

# כפתור העין מתחת לדוגמה: פותח חלון עם התמונות והפרומפט (הנתונים ב-EX שבשקפים.js)
EYE_CSS = '''
.eye{width:84px;height:84px;border-radius:50%;border:3px solid var(--lm-blue-deep);background:#fff;color:var(--lm-blue-deep);cursor:pointer;display:inline-flex;align-items:center;justify-content:center;padding:0}
.eye:hover{background:var(--lm-blue-deep);color:#fff}
#exm{position:fixed;inset:0;background:rgba(10,30,50,.75);z-index:9999;display:none;align-items:center;justify-content:center;padding:3vh 3vw}
#exm.on{display:flex}
#exm .pan{background:#fff;border-radius:18px;max-width:94vw;max-height:94vh;overflow:auto;padding:28px 32px;position:relative;direction:rtl;font-family:inherit}
#exm .x{position:absolute;top:12px;left:12px;width:44px;height:44px;border-radius:50%;border:2px solid #ccc;background:#fff;font-size:24px;cursor:pointer}
#exm .imgs{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin:10px 0 18px}
#exm .imgs img{height:42vh;border-radius:10px;cursor:zoom-in}
#exm .imgs img.big{height:80vh}
#exm h4{margin:14px 0 6px;font-size:20px;color:var(--lm-blue-deep)}
#exm pre{margin:0;white-space:pre-wrap;font:inherit;font-size:19px;line-height:1.5;background:#F2F8FB;border:1px solid #cfe3ea;border-radius:10px;padding:14px 16px}
#exm pre.en{direction:ltr;text-align:left}
#exm .ttl{margin:0 0 1.6vh;font-size:clamp(22px,4vh,46px);font-weight:800;color:var(--lm-blue-deep);text-align:center}
#exm .cds{display:grid;grid-template-columns:repeat(3,1fr);gap:1.6vh;width:min(1200px,86vw,100vh)}
#exm .cds div{background:#F2F8FB;border:1px solid #cfe3ea;border-radius:14px;padding:1.4vh}
#exm .cds img{display:block;width:100%;aspect-ratio:488/390;height:auto;max-height:28vh;object-fit:cover;border-radius:10px;margin-bottom:1vh}
#exm .cds b{display:block;font-size:clamp(16px,3vh,40px);color:var(--lm-blue-deep);margin-bottom:.4vh}
#exm .cds span{font-size:clamp(14px,2.3vh,30px);line-height:1.3}
.eyelab{display:inline-flex;flex-direction:column;align-items:center;gap:10px;font-size:34px;font-weight:700;color:var(--lm-blue-deep)}
#exm .cp{margin-top:8px;font:inherit;font-weight:800;font-size:16px;border:0;border-radius:8px;padding:8px 20px;cursor:pointer;background:var(--lm-orange);color:var(--lm-ink)}
'''
EYE_JS = '''<script>
(function(){
 var m=document.createElement('div'); m.id='exm'; m.innerHTML='<div class="pan"><button class="x" type="button" aria-label="סגירה">&times;</button><div class="in"></div></div>'; document.body.appendChild(m);
 function close(){ m.classList.remove('on'); }
 m.addEventListener('click',function(e){ if(e.target===m||e.target.classList.contains('x')) close(); });
 document.addEventListener('keydown',function(e){ if(m.classList.contains('on')){ e.stopPropagation(); e.preventDefault(); if(e.key==='Escape') close(); } },true);
 document.addEventListener('click',function(e){
  var z=e.target.closest&&e.target.closest('img.zoomable'); if(z){ e.stopPropagation(); e.preventDefault();
   m.querySelector('.in').innerHTML='<img src="'+(z.getAttribute('data-full')||z.src)+'" alt="" style="display:block;max-height:86vh;max-width:88vw;margin:0 auto">'; m.classList.add('on'); return; }
  var b=e.target.closest&&e.target.closest('.eye'); if(!b) return; e.stopPropagation(); e.preventDefault();
  var d=EX[b.getAttribute('data-ex')]; if(!d) return;
  var h=d.imgs.length?'<div class="imgs">'+d.imgs.map(function(s){return '<img src="'+s+'" alt="">'}).join('')+'</div>':'';
  if(d.title) h+='<h3 class="ttl">'+d.title+'</h3>';
  if(d.cards) h+='<div class="cds">'+d.cards.map(function(c){return '<div>'+(c[2]?'<img src="'+c[2]+'" alt="">':'')+'<b>'+c[0]+'</b><span>'+c[1]+'</span></div>'}).join('')+'</div>';
  d.prompts.forEach(function(p,i){ var en=/^[A-Za-z]/.test(p[1]); h+='<h4>'+p[0]+'</h4><pre'+(en?' class="en"':'')+'>'+p[1]+'</pre><button class="cp" type="button" data-i="'+i+'">העתקה</button>'; });
  var box=m.querySelector('.in'); box.innerHTML=h;
  box.querySelectorAll('.imgs img').forEach(function(im){ im.onclick=function(){ im.classList.toggle('big'); }; });
  box.querySelectorAll('.cp').forEach(function(c){ c.onclick=function(){ var t=d.prompts[+c.getAttribute('data-i')][1]; (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){c.textContent='הועתק'},function(){c.textContent='לא הועתק'}); setTimeout(function(){c.textContent='העתקה'},1500); }; });
  m.classList.add('on');
 },true);
})();
</script>
</body>'''
swap('</style>', EYE_CSS + '</style>')
swap('</body>', EYE_JS)

swap('</style>', '.seq .trio>div{display:flex;flex-direction:column}\n.seq .screen{flex:1}\n.seq .screen .body{display:flex;flex-direction:column;align-items:center;justify-content:center}\n.seq .screen .body img{max-height:340px!important}\n.seq .screen .body video{max-height:190px!important}\n.seq .trio{margin-top:20px}\n</style>')
# שקף הרצף: שלוש עמודות קבועות, והסרטון לא מותח את הרשת
swap('</style>', '.seq .trio>div{min-width:0}\n.seq .trio video{width:100%;max-height:430px;object-fit:contain;background:#000}\n</style>')

swap("<h1>נתראה <span class=\"mark\">בסדנה 3</span></h1>", "<h1>תודה <span class=\"mark\">שהייתם איתי</span></h1>")
swap("<p class=\"lede\">יום שני, 23.11, 20:00. מגיליון לפוסטר מאויר עם AI.</p>",
     "")

# כפתור קבוע בסרגל התחתון: דף המיזמים המחוזיים באתר תקשוב ירושלמי (בשתי המצגות)
PROJECTS = 'https://sites.google.com/manhischools.org.il/tikshuv-yerushalmi/%D7%91%D7%99%D7%AA/%D7%9E%D7%99%D7%96%D7%9E%D7%99%D7%9D-%D7%9E%D7%97%D7%95%D7%96%D7%99%D7%99%D7%9D'
swap('  <button id="tocBtn">תוכן העניינים</button>',
     '  <a class="navlink" href="' + PROJECTS + '" target="_blank" rel="noopener">המיזמים המחוזיים</a>\n  <button id="tocBtn">תוכן העניינים</button>')
swap('</style>', '.navbar .navlink{font:700 12px var(--lm-font);border:2px solid var(--lm-orange);background:#fff;color:var(--lm-orange);border-radius:6px;padding:3px 8px;text-decoration:none;white-space:nowrap}\n.navbar .navlink:hover{background:var(--lm-orange);color:#fff}\n</style>')

# מפגש 2: שני סוגי שקפים נוספים מתוך מצגות Vids של המרתון. הסיור בדף הפתיחה (guide) וטבלת הקרדיטים (credits)
swap('var CLS = {', '''R.guide=function(s){return head(s)+'<p class="lede">'+s.howto+'</p><div class="gd"><img src="'+GUIDE_IMG+'" alt="">'+
  GUIDE.map(function(g,i){return '<button type="button" class="gd-z" style="'+g.z+'" data-g="'+i+'"></button>'}).join('')+
  GUIDE.map(function(g,i){return '<div class="gd-pop" data-p="'+i+'" style="'+g.pop+'"><span class="gd-tag'+(g.isNew?' new':'')+'">'+g.tag+'</span><h4>'+g.title+'</h4><p>'+g.text+'</p></div>'}).join('')+'</div>'};
R.stepvid=function(s){
  // סרטון מקומי (mp4) משמאל, וצילום המסך עובר מתחת לשלבים
  if(s.mp4) return head(s)+'<div class="sv"><div><ol class="steps">'+s.steps.map(function(i){return '<li><div>'+i+'</div></li>'}).join('')+'</ol>'+
    (s.img?'<img class="zoomable sv-shot" src="'+s.img+'" alt="">':'')+'</div>'+
    '<div class="sv-v"><video src="'+s.mp4+'" controls playsinline></video></div></div>';
  return head(s)+'<div class="sv"><ol class="steps">'+s.steps.map(function(i){return '<li><div>'+i+'</div></li>'}).join('')+'</ol>'+
  '<div class="sv-v">'+(s.img?'<img class="zoomable" src="'+s.img+'" alt="" style="display:block;width:100%;border-radius:16px;box-shadow:0 8px 30px rgba(0,0,0,.15);cursor:zoom-in">':'<iframe src="'+s.video+'" allowfullscreen allow="fullscreen" loading="lazy"></iframe>')+(s.editUrl?'<a class="sv-link" href="'+s.editUrl+'" target="_blank" rel="noopener">לצפייה בעריכה ב-Vids</a>':'')+'</div></div>'};
R.credits=function(s){return head(s)+lede(s)+'<table class="cred"><tr><th></th>'+s.columns.map(function(c){return '<th><b>'+c[0]+'</b><small>'+c[1]+'</small></th>'}).join('')+'</tr>'+
  s.rows.map(function(r){return '<tr><th>'+r[0]+'</th>'+r[1].map(function(v){return '<td>'+v+'</td>'}).join('')+'</tr>'}).join('')+'</table><p class="cred-foot">'+s.foot+'</p>'};
var CLS = {''') if PART == '2' else None
if PART == '2':
    swap('</style>', '''
.gd{position:relative;display:table;margin:16px auto 0;border-radius:18px;overflow:visible;box-shadow:0 10px 40px rgba(0,0,0,.15)}
.gd img{display:block;max-height:620px;max-width:1500px;border-radius:18px}
.gd-z{position:absolute;border:0;background:transparent;cursor:pointer;border-radius:12px}
.gd-z:hover,.gd-z.on{outline:5px solid var(--lm-orange);background:rgba(250,117,72,.12)}
.gd-pop{display:none;position:absolute;width:520px;background:#fff;border-radius:16px;padding:22px 26px;box-shadow:0 12px 40px rgba(0,0,0,.3);z-index:5;text-align:right}
.gd-pop.on{display:block}
.gd-pop h4{margin:8px 0;font-size:36px;color:var(--lm-blue-deep)}
.gd-pop p{margin:0;font-size:27px;line-height:1.5}
.gd-tag{display:inline-block;font-size:22px;font-weight:800;padding:4px 14px;border-radius:99px;background:#E6F4FA;color:var(--lm-blue-deep)}
.gd-tag.new{background:var(--lm-orange);color:#fff}
.cred{width:100%;border-collapse:separate;border-spacing:6px;margin-top:6px;font-size:30px;text-align:center}
.cred th,.cred td{background:#F2F8FB;border-radius:10px;padding:8px 10px}
.cred tr:first-child th{background:var(--lm-blue-deep);color:#fff}
.cred tr:first-child th:first-child{background:transparent}
.cred tr:first-child b{display:block;font-size:27px}
.cred tr:first-child small{display:block;font-size:21px;font-weight:400;opacity:.85}
.cred tr th:first-child{text-align:right;color:var(--lm-blue-deep)}
.cred-foot{font-size:24px;margin:6px 0 0}
.credslide .lede{font-size:36px;margin-bottom:0}
.checks li{font-size:54px;margin-bottom:14px}
.sv{display:grid;grid-template-columns:1fr 760px;gap:60px;align-items:start;margin-top:20px}
.sv .steps li{font-size:44px}
.sv-v iframe{display:block;width:100%;height:430px;border:0;border-radius:16px;background:#000}
.sv-v video{display:block;width:100%;max-height:600px;border-radius:16px;background:#000}
.sv-shot{display:block;max-height:230px;max-width:100%;margin-top:18px;margin-right:auto;border-radius:12px;box-shadow:0 6px 24px rgba(0,0,0,.15);cursor:zoom-in}
.sv-link{display:inline-block;margin-top:16px;font-size:30px;font-weight:700;color:var(--lm-blue-deep)}
.iv .trio .arrow{visibility:visible}
.iv .trio iframe,.iv .trio img{height:470px!important}
.iv .trio{margin-top:20px}
</style>''')
    swap('</body>', '''<script>
document.addEventListener('click',function(e){
 var z=e.target.closest&&e.target.closest('.gd-z'), gd=e.target.closest&&e.target.closest('.gd');
 if(e.target.closest&&e.target.closest('.gd-pop')) return;
 document.querySelectorAll('.gd-pop.on,.gd-z.on').forEach(function(x){x.classList.remove('on')});
 if(z){ e.stopPropagation(); z.classList.add('on'); gd.querySelector('.gd-pop[data-p="'+z.dataset.g+'"]').classList.add('on'); }
},true);
</script>
</body>''')


# שקף הסיום: בלי הכפתור "שאלות? כתבו לי בווטסאפ"
swap("""'<a class="cta" href="https://wa.me/972523930628" target="_blank" rel="noopener">שאלות? כתבו לי בווטסאפ</a>'+""", "''+")

# שקף המנחה: כפתור בלי קישור (כתובת ריקה) מוצג כטקסט בלבד
swap("""groups.map(function(g){return '<div class="ray"><i></i><a href="'+g[1]+'" target="_blank" rel="noopener">'""",
     """groups.map(function(g){return '<div class="ray"><i></i>'+(g[1]?'<a href="'+g[1]+'" target="_blank" rel="noopener">':'<a style="cursor:default">')""")

# רשימות סימון בכתב גדול גם במפגש 1 (כמו במפגש 2)
if PART == '1':
    swap('</style>', '.checks li{font-size:54px;margin-bottom:14px}\n</style>')

# כפתור פדלט קבוע בסרגל התחתון, עם חללית קטנה. לחיצה פותחת את הפדלט.
PADLET = 'https://padlet.com/shirarothz/padlet-s025x0sisu9j0csjg40s'
ROCKET = ('<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"/>'
          '<path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.35 22.35 0 0 1-4 2z"/>'
          '<path d="M9 12H4s.55-3.03 2-4c1.62-1.08 5 0 5 0"/><path d="M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5"/></svg>')
swap('  <button id="tocBtn">תוכן העניינים</button>',
     '  <a class="navlink padbtn" href="' + PADLET + '" target="_blank" rel="noopener">' + ROCKET + 'פדלט התוצרים</a>\n  <button id="tocBtn">תוכן העניינים</button>')
swap('</style>', '.navbar .padbtn{display:inline-flex;align-items:center;gap:5px}\n</style>')
open(OUT, 'w', encoding='utf-8').write(html)
print('built', len(html))
