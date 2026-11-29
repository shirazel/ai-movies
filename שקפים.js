/* ===== השקפים של ההשתלמות בשלומי, 29.11: סרטונים עם AI =====
   זה הקובץ שעורכים. אחרי שינוי מריצים את בניית-מצגת.py, והוא בונה את מצגת-סרטונים.html
   על המנוע והעיצוב של מצגות נובמבר. */
var RECORDING = '';
var NOTEBOOK = '';
var FORM_LINK = '', QR_SVG = '', SHEET_LINK = '';
var CODES = [];
var READY_SCRIPT = '';

var IMG = 'style="display:block;max-width:100%;max-height:430px;margin:0 auto;border-radius:8px"';
var BOXTXT = 'style="direction:rtl;text-align:right;font-size:30px;line-height:1.6"';

var P_IDEA = [
'אני רוצה להכין סרטון קצר, של כדקה, על [הנושא].',
'עזור לי לגבש את הרעיון. שאל אותי שאלה אחת בכל פעם: על מה הסרטון, למי הוא מיועד, מה המסר, מי הדמות הראשית ואיזה סגנון.',
'בסוף כתוב סיכום קצר: הרעיון במשפט אחד, קהל, מסר, דמות וסגנון.'].join('\n');

var P_STORY = [
'אני רוצה להכין סרטון קצר, של כדקה, על הפרויקט שלי. [מצורפים צילומי מסך מהפרויקט / האפיון שגיבשנו]',
'שאל אותי כמה שאלות, ואז בנה איתי סטוריבורד בטבלה של 6 סצנות.',
'העמודות: מספר סצנה | מה רואים | זווית צילום.',
'גוון בזוויות הצילום.',
'מעל הטבלה כתוב תיאור קצר של הדמות הראשית: איך היא נראית ומה היא לובשת.'].join('\n');

var P_STORY2 = [
'עכשיו הוסף לטבלה 4 עמודות: פרומפט לתמונת התחלה | פרומפט לתמונת סיום | פרומפט להנפשה | קריינות.',
'כתוב פרומפטים מלאים, שאפשר להעתיק כמו שהם.',
'פרומפט לתמונת סיום כתוב רק לסצנות שיש בהן פעולה. בשאר כתוב "אין".',
'בפרומפט להנפשה כתוב בקצרה מה זז ואיך המצלמה זזה.',
'בסוף כל פרומפט לתמונה כתוב: שמור על אותה דמות ואותו סגנון כמו בתמונה המצורפת.'].join('\n');

var P_CHARACTER = [
'צור תמונה של הדמות הראשית מהסטוריבורד.',
'כל הגוף, על רקע לבן.',
'סגנון: [איור צבעוני / ריאליסטי / תלת-ממד].'].join('\n');

var P_SCENE = [
'שמור על אותה דמות ואותו סגנון כמו בתמונה המצורפת.'].join('\n');

var P_EDIT = [
'מצורפים קטעי וידאו, טבלה עם כותרת לכל קטע, וקובץ מוזיקה.',
'ערוך מהם סרטון אחד, לפי הסדר בטבלה.',
'הוסף את הכותרות בעברית, בתחתית המסך, כל כותרת בזמן של הקטע שלה.',
'הוסף את המוזיקה ברקע, עם דעיכה בסוף.',
'תן לי קובץ MP4 להורדה.'].join('\n');

/* ===== כפתור העין בשקפי הדוגמאות: התמונות של כל סרטון (הפרומפטים יבואו בשקפי הנושא עצמו) =====
   התמונות בתיקייה תמונות-דוגמאות. דוגמה בלי תמונות ובלי פרומפט לא מקבלת כפתור. */
var EX = {
 clapper:{imgs:['media/קלאפר.jpg'], prompts:[]},
 menu:{imgs:['media/תפריט.jpg'], prompts:[
  ['פרומפט לתמונה',['צור תמונה אחת מחולקת ל-4 חלקים שווים (2 על 2), בסגנון תפריט יוקרתי בשחור וזהב.','חלק 1: כריכה של תפריט קינוחים, עם הכותרת "קינוחים".','חלקים 2 עד 4: עמוד לכל קינוח, עם צילום קרוב של הקינוח ושמו מתחתיו: עוגת שוקולד, טארט פירות, עוגת גבינה.','פונט ברור, עברית תקינה ללא שגיאות.'].join(String.fromCharCode(10))],
  ['פרומפט להנפשה','הנפש את הסטוריבורד לסרטון אחד: קודם הכריכה, ואז עמוד אחרי עמוד.']]},
 angles:{imgs:[], prompts:[], title:'זוויות צילום',
  cards:[['שוט רחב','פתיחה. איפה אנחנו','media/זווית-1.jpg'],['שוט בינוני','הדמות עושה משהו','media/זווית-2.jpg'],['תקריב','רגש, פנים','media/זווית-3.jpg'],
         ['פרט קרוב','חפץ חשוב','media/זווית-4.jpg'],['מלמעלה','הדמות קטנה, אבודה','media/זווית-5.jpg'],['מלמטה','הדמות חזקה, מרשימה','media/זווית-6.jpg']]},
 seq:{imgs:[], prompts:[
  ['פרומפט לתמונה','תמונה אחת ב-4 חלקים, רצף של [הנושא]: בכל חלק [מה משתנה]. סגנון: [הסגנון].'],
  ['פרומפט להנפשה','הנפש את הסטוריבורד לסרטון אחד: חלק אחרי חלק, לפי הסדר.']]},
 song:{imgs:[], title:'רעיון נוסף: שיר ברצף',
  cards:[['דוגמה: כמו צמח בר','<a href="https://docs.google.com/document/d/1o2mlRvaPSXrVP0wIKEJTr-WSSoseBdt3PEseRg4Khwk/edit?usp=sharing" target="_blank" rel="noopener">הטבלה עם הבית הראשון</a>','']],
  prompts:[
  ['איך','בונים טבלה בעצמכם: בכל שורה 2 שורות מהשיר, ולידן ההסבר שלכם: מה רואים. למשל: "כמו צמח בר".'],
  ['פרומפט לתמונה',['[מדביקים את הטבלה]','צור תמונה אחת מחולקת לחלקים שווים: חלק לכל שורה בטבלה, לפי הסדר ולפי ההסבר.','אותה דמות ואותו סגנון בכל החלקים. סגנון: [למשל איור בצבעי מים].','בלי טקסט בתמונה.'].join(String.fromCharCode(10))],
  ['פרומפט להנפשה','הנפש את הסטוריבורד לסרטון אחד: חלק אחרי חלק, לפי הסדר.']]},
 character:{imgs:[], title:'מומלץ לאפיין את הדמות',
  cards:[['גיל','ילד, נער, מבוגר',''],['מראה','שיער, עיניים, גובה',''],['בגדים','צבעים וסגנון',''],
         ['פרט מזהה','כובע, תיק, משקפיים',''],['אופי','שמח, סקרן, ביישן',''],['סגנון','מצויר, ריאליסטי, תלת-ממד','']],
  prompts:[['פרומפט לדוגמה',['צור תמונה של הדמות הראשית: [גיל], [מראה], לובש/ת [בגדים], עם [פרט מזהה]. הבעה: [אופי].','כל הגוף, על רקע לבן. סגנון: [סגנון].'].join(String.fromCharCode(10))]]},
 donut:{imgs:['media/סופגניה-1.jpg','media/סופגניה-2.jpg','media/סופגניה-3.jpg','media/סופגניה-4.jpg','media/סופגניה-5.jpg','media/סופגניה-6.jpg'], prompts:[]}
};
function eyeBtn(k){ return '<button class="eye" type="button" data-ex="'+k+'" aria-label="התמונות והפרומפט"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7S1 12 1 12z"/><circle cx="12" cy="12" r="3"/></svg></button>'; }

function bulbBtn(k){ return '<button class="eye" type="button" data-ex="'+k+'" aria-label="רעיון נוסף"><svg viewBox="0 0 24 24" width="44" height="44" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg></button>'; }

var IDEAS = [
 {title:'גיבוש הרעיון', desc:'', cols:[], prompt:P_IDEA},
 {title:'סטוריבורד ל-6 סצנות', desc:'', cols:[], prompt:P_STORY},
 {title:'פרומפטים לסטוריבורד', desc:'', cols:[], prompt:P_STORY2},
 {title:'הדמות הראשית', desc:'', cols:[], prompt:P_CHARACTER},
 {title:'תפריט קינוחים: תמונה', desc:'', cols:[], prompt:['צור תמונה אחת מחולקת ל-4 חלקים שווים (2 על 2), בסגנון תפריט יוקרתי בשחור וזהב.','חלק 1: כריכה של תפריט קינוחים, עם הכותרת "קינוחים".','חלקים 2 עד 4: עמוד לכל קינוח, עם צילום קרוב של הקינוח ושמו מתחתיו: עוגת שוקולד, טארט פירות, עוגת גבינה.','פונט ברור, עברית תקינה ללא שגיאות.'].join(String.fromCharCode(10))},
 {title:'תפריט קינוחים: הנפשה', desc:'', cols:[], prompt:'הנפש את הסטוריבורד לסרטון אחד: קודם הכריכה, ואז עמוד אחרי עמוד.'}
];
function buildPrompt(it){ return it.prompt; }

var SLIDES = [
 {kind:'hero', hint:'פתיחה'},

 {kind:'about', hint:'מי מנחה', eyebrow:'מי מעבירה את ההשתלמות', title:'שירה רוט זליקוביץ',
  role:'מומחית בטכנולוגיות בחינוך ובהוראה יצירתית עם AI',
  bio:['אחרי שנים רבות בעולמות התקשורת החזותית, הפרסום והשיווק, עברתי לעולם של טכנולוגיות בלמידה.',
       'אני אוהבת במיוחד את החיבור בין יצירתיות, עיצוב, טכנולוגיה ולמידה.',
       'ואני פשוט עפה על AI, ועל הדרך שבה הוא מאפשר לנו ליצור דברים שפעם נראו בלתי אפשריים.'],
  groups:[['הוראה יצירתית עם AI','','wa'],
          ['יצירות של תקווה','https://padlet.com/shira30/ai-k8rztyu3t8ivnzry','star'],
          ['הפרומפט היומי','https://www.lomdot.org/dailyprompt','star']]},

 {kind:'agenda', cls:'soft', hint:'סדר היום', eyebrow:'על סדר היום', title:'מה נעשה היום',
  grid:[['01','סוגי סרטונים'],['02','מטקסט לווידאו'],['03','מתמונה לווידאו'],['04','התחלה וסוף ב-Flow'],['05','סטוריבורד'],['06','דמות ומקום'],['07','תמונות לסצנות'],['08','מנפישים את הסצנות']]},

 {kind:'moment', cls:'teal', hint:'מפגש 1', title:'<div style="font-size:44px;font-weight:800;color:var(--lm-blue-deep);margin-bottom:10px">מפגש 1</div>בואו נעשה מזה <span class="mark">סרט...</span>',
  beats:[['1','טכניקות'],['2','סטוריבורד'],['3','תמונות לסצנות']]},

 {kind:'flow', hint:'סוגי סרטונים', num:'01', eyebrow:'מה נעשה', title:'סוגי <span class="mark">סרטונים</span>',
  boxes:[['תמונה שמתעוררת','<div '+BOXTXT+'>תמונה אחת<br>תנועה עדינה<br>רגע אחד</div>','',''],
         ['סרטון מצגת','<div '+BOXTXT+'>תמונה אחרי תמונה<br>כותרת לכל תמונה<br>מוזיקה ברקע</div>','',''],
         ['סיפור עם דמות','<div '+BOXTXT+'>סצנה אחרי סצנה<br>דמות שחוזרת<br>התחלה, אמצע וסוף</div>','','']]},

 {kind:'flow', cls:'ex', hint:'דוגמאות', eyebrow:'סוגי סרטונים', title:'ככה זה <span class="mark">נראה</span>',
  boxes:[['תמונה שמתעוררת לחיים','<video src="media/שער.mp4" poster="media/שער.jpg" controls loop playsinline></video>',eyeBtn('clapper'),''],
         ['סרטון מצגת','<video src="media/דוגמה-תפריט.mp4" poster="media/דוגמה-תפריט.jpg" controls loop playsinline></video>',eyeBtn('menu'),'']]},

 {kind:'flow', cls:'ex', hint:'דוגמאות 2', eyebrow:'סוגי סרטונים', title:'ככה זה <span class="mark">נראה</span>',
  boxes:[['עלילה זורמת','<video src="media/דוגמה-סופגניה-בלי-כותרת.mp4" poster="media/סופגניה-1.jpg" controls loop playsinline></video>',eyeBtn('donut'),''],
         ['סרט עלילתי','<iframe src="https://www.canva.com/design/DAHIJ1yyG-0/5LyOaDQmu7BBAWNodKU06A/watch?embed" allowfullscreen allow="fullscreen" loading="lazy"></iframe>','','']]},

 {kind:'steps', hint:'מטקסט לווידאו', num:'02', eyebrow:'ב-Canva', title:'מטקסט <span class="mark">לווידאו</span>',
  steps:['פותחים עיצוב ב-Canva',
         'ב-Apps בוחרים Magic Media (מדיה קסם)',
         'עוברים ללשונית Videos',
         'כותבים מה רואים, מה זז ואיך המצלמה זזה',
         'שומרים כ-MP4']},

 {kind:'flow', cls:'ex one', hint:'דוגמה מטקסט', eyebrow:'ב-Canva', title:'מטקסט <span class="mark">לווידאו</span>',
  boxes:[['ילדה בירושלים','<video src="media/ילדה בירושלים.mp4" poster="media/ירושלים.jpg" controls loop playsinline></video>','"ילדה הולכת ברחוב יפו בירושלים ואוכלת גלידה"','']]},

 {kind:'steps', hint:'תמונה מעניינת', num:'03', eyebrow:'מתמונה לווידאו', title:'יוצרים תמונה <span class="mark">מעניינת</span>',
  steps:['פותחים Gemini או ChatGPT',
         'נותנים הנחיה לתמונה עם תיאור: מה קורה, איפה, מי הגיבור או הגיבורים, אווירה וסגנון',
         'אפשר לצרף תמונת רפרנס',
         'שומרים את התמונה']},

 {kind:'steps', hint:'תמונה בודדת ב-Canva', num:'03', eyebrow:'מתמונה לווידאו', title:'הנפשה <span class="mark">ב-Canva</span>',
  steps:['פותחים עיצוב וידאו חדש',
         'מעלים את התמונה',
         'מנפישים: אנימציה פשוטה, או קטע וידאו עם הבינה של Canva',
         'שומרים כ-MP4']},

 {kind:'flow', cls:'seq', hint:'רצף בתמונה אחת', eyebrow:'הנפשה', title:'רצף תמונות <span class="mark">בתמונה אחת</span>',
  boxes:[['פרומפט לתמונה','<div '+BOXTXT+'>תמונה אחת ב-4 חלקים: כריכה של תפריט קינוחים, ו-3 עמודים עם עוגה אחרת בכל עמוד. שחור וזהב, יוקרתי.</div>',eyeBtn('seq').replace('<button ','<button style="visibility:hidden" tabindex="-1" aria-hidden="true" '),''],
         ['התמונה','<img src="media/תפריט.jpg" alt="התמונה עם כל העמודים" '+IMG+'>',eyeBtn('seq'),''],
         ['פרומפט להנפשה','<div '+BOXTXT+'>הנפש את הסטוריבורד לסרטון אחד: קודם הכריכה, ואז עמוד אחרי עמוד.</div><video src="media/דוגמה-תפריט.mp4" poster="media/דוגמה-תפריט.jpg" controls loop playsinline style="display:block;width:100%;max-height:260px;margin-top:18px;border-radius:8px;background:#000"></video>',bulbBtn('song'),'']]},

 {kind:'steps', hint:'תמונה בודדת ב-Flow', num:'03', eyebrow:'מתמונה לווידאו', title:'הנפשה <span class="mark">ב-Flow</span>',
  steps:['נכנסים ל-Flow ופותחים פרויקט חדש',
         'בוחרים יצירה מתמונות (<bdi dir="ltr">Frames to Video</bdi>)',
         'מעלים תמונה אחת, כתמונת התחלה',
         'כותבים מה זז בתמונה, ואיך המצלמה זזה',
         'שומרים כ-MP4']},

 {kind:'steps', hint:'התחלה וסוף ב-Flow', num:'04', eyebrow:'הנפשה', title:'התחלה וסוף <span class="mark">ב-Flow</span>',
  steps:['נכנסים ל-Flow',
         'בוחרים יצירה מתמונות (<bdi dir="ltr">Frames to Video</bdi>)',
         'מעלים תמונת התחלה ותמונת סיום',
         'כותבים מה קורה ביניהן, ואיך המצלמה זזה',
         'מורידים את הקטע']},

 {kind:'checks', hint:'בוחרים רעיון', eyebrow:'', title:'בוחרים <span class="mark">רעיון</span>',
  items:['על מה הסרטון? משפט אחד',
         'למי הוא מיועד?',
         'מה רוצים שירגישו או ידעו בסוף?',
         'איזה סגנון: מצויר, מציאותי, פלסטלינה...']},

 {kind:'prompt', hint:'מגבשים את הרעיון', eyebrow:'לפני הסטוריבורד', title:'מגבשים <span class="mark">את הרעיון</span>',
  label:'הפרומפט לגיבוש הרעיון', code:P_IDEA,
  steps:['פותחים צ׳אט בינה מלאכותית (Gemini, ChatGPT, Claude)',
         'מעתיקים את הפרומפט ומשלימים את הנושא',
         'עונים על השאלות',
         'שומרים את הסיכום, הוא הבסיס לסטוריבורד']},

 {kind:'cards', cols:1, hint:'יוצרים סטוריבורד', num:'05', eyebrow:'סטוריבורד', title:'יוצרים <span class="mark">סטוריבורד</span>',
  lede:'<span style="display:flex;gap:70px;align-items:flex-start;margin-top:-20px"><span style="flex:1;font-size:44px;line-height:1.5"><b style="color:var(--lm-blue-deep)">מה זה סטוריבורד?</b><br>סטוריבורד הוא תסריט מצויר של הסרט: סדרה של ציורים קטנים, אחד לכל סצנה, עם הסבר קצר מתחת לכל ציור. הוא נולד בעולם הקולנוע והאנימציה, באולפני דיסני בשנות ה-30, וגם היום מתכננים בעזרתו סרטים, פרסומות וסרטוני אנימציה. כך רואים את כל הסרט לפני שמתחילים לייצר, ומתקנים על הנייר ולא בעבודה עצמה.<br><br><b>אצלנו הסטוריבורד הוא טבלה: לכל סצנה מה רואים, זווית צילום וקריינות.</b></span><img class="zoomable" data-full="media/סטוריבורד-גדול.jpg" src="media/סטוריבורד-קטן.png?v=2" alt="לוח סטוריבורד" style="cursor:zoom-in;height:700px;flex:0 0 auto;transform:translateY(-60px) rotate(-4deg);filter:drop-shadow(18px 22px 26px rgba(0,0,0,.28));margin-left:-260px"></span>',
  items:[]},

 {kind:'prompt', hint:'סטוריבורד', num:'05', eyebrow:'סטוריבורד, חלק א', title:'בונים <span class="mark">סטוריבורד</span>',
  label:'הפרומפט לסטוריבורד', code:P_STORY,
  steps:['פותחים צ׳אט בינה מלאכותית (Gemini, ChatGPT, Claude)',
         'מצרפים צילומי מסך מהפרויקט, כמה שיותר',
         'עונים על השאלות שלו',
         'בודקים: בכל סצנה פעולה אחת'],
  note:'<span class="eyelab">'+eyeBtn('angles')+'<span>זוויות צילום</span></span>'},

 {kind:'prompt', hint:'פרומפטים לסטוריבורד', num:'05', eyebrow:'סטוריבורד, חלק ב', title:'מוסיפים <span class="mark">פרומפטים</span>',
  label:'הפרומפט לחלק ב', code:P_STORY2,
  steps:['ממשיכים באותה שיחה, אחרי שמרוצים מהסיפור',
         'מדביקים את הפרומפט',
         'מייצאים ל-Google Docs (שיתוף וייצוא, ואז ייצוא ל-Docs)'], note:''},

 {kind:'prompt', hint:'דמות ומקום', num:'06', eyebrow:'שלב שני', title:'הדמות <span class="mark">והמקום</span>',
  label:'הפרומפט לדמות', code:P_CHARACTER,
  steps:['ממשיכים באותה שיחה',
         'יוצרים את הדמות, ואם צריך גם את המקום',
         'מדייקים עד שמרוצים',
         'שומרים את התמונה'],
  note:'<span class="eyelab">'+eyeBtn('character')+'<span>אפיון הדמות</span></span>'},

 {kind:'steps', hint:'תמונות לסצנות', num:'07', eyebrow:'שלב שלישי', title:'תמונה <span class="mark">לכל סצנה</span>',
  steps:['רק 3 הסצנות שמנפישים',
         'מעתיקים מהטבלה את הפרומפט לתמונת התחלה',
         'מצרפים את תמונת הדמות',
         'אם יש בסצנה פעולה, עושים אותו דבר עם הפרומפט לתמונת סיום',
         'שומרים את כל התמונות']},

 {kind:'steps', hint:'מנפישים', num:'08', eyebrow:'שלב רביעי', title:'מנפישים <span class="mark">את הסצנות</span>',
  steps:['לכל סצנה בוחרים טכניקה: תמונה אחת ב-Canva או ב-Flow, התחלה וסוף <span style="white-space:nowrap">ב-Flow</span>',
         'מעתיקים מהטבלה את הפרומפט להנפשה',
         'שומרים כל קטע כ-MP4']},

 {kind:'end', hint:'סיום'},

 {kind:'ideas', cls:'soft', hint:'חבילת הפרומפטים', eyebrow:'חבילת הפרומפטים', title:'כל הפרומפטים',
  lede:'לוחצים על ריבוע, ונפתח הפרומפט להעתקה.'},

 {kind:'links', cls:'soft', hint:'כל הקישורים', eyebrow:'למנחה', title:'כל הקישורים',
  groups:[
   ['תמונות', [['Gemini','https://gemini.google.com/'],['ChatGPT','https://chatgpt.com/']]],
   ['הנפשה', [['Flow','https://labs.google/flow'],['Canva','https://www.canva.com/']]]
  ]}
];
